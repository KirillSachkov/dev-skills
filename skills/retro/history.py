"""Index a bounded sample of work turns. Never print transcript text."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess


def instant(value):
    if isinstance(value, int):
        return datetime.fromtimestamp(value / 1000, timezone.utc)
    dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if dt.tzinfo is None:
        raise ValueError
    return dt.astimezone(timezone.utc)


def body(parts, *, allow_local_image=False):
    if isinstance(parts, str):
        return parts
    allowed = ('text', 'image', 'input_text', 'input_image')
    if allow_local_image:
        allowed += ('localImage',)
    if isinstance(parts, list) and all(p.get('type') in allowed for p in parts):
        return ' '.join(p['text'] for p in parts if p['type'] in ('text', 'input_text'))
    return ''


def has_user_events(stream, cwd):
    """Choose one representation within the same scope as the indexing pass."""
    for raw in stream:
        try:
            row = json.loads(raw)
            if row.get('type') == 'turn_context' and row['payload'].get('cwd', cwd) != cwd:
                break
            if row.get('type') == 'event_msg' and row['payload'].get('type') == 'user_message':
                return True
        except BAD:
            continue
    return False


def local(provider, row, cwd):
    if provider == 'codex':
        data = row.get('payload', {})
        if row.get('type') == 'response_item' and data.get('type') == 'message' and data.get('role') == 'user':
            return body(data['content'])
        if row.get('type') == 'event_msg' and data.get('type') == 'user_message':
            return data['message']
    elif (row.get('type') == 'user' and row.get('cwd') == cwd
          and not any(row.get(k) for k in ('isSidechain', 'isMeta', 'agentId', 'sourceToolAssistantUUID'))
          and row.get('promptSource') in (None, 'user', 'interactive')
          and row.get('turnOrigin') in (None, 'user', 'interactive')):
        return body(row['message']['content'])
    return ''


PRIVATE = re.compile(r'family|nutrition|семь[яеию]|реб[её]н|дет[ие]|парол|секрет|токен|password|secret|token|api.?key|bearer|private key|\S+@\S+|[\w-]{32,}', re.I)
CUE = re.compile(r'\b(нет|не|уже|сам[аи]?|опять|снова|зачем|ошиб\w*|слом\w*|no|wrong|again|already)\b', re.I)
GENERATED = re.compile(r'^(?:\[bb\b|<|# AGENTS\.md|\[Request interrupted|\[system|This session is being continued)', re.I)
BAD = (KeyError, ValueError, TypeError, AttributeError, OverflowError, OSError, subprocess.SubprocessError)


class Index:
    def __init__(self, args):
        self.args = args
        self.coverage = {}
        self.rows = {}

    def add(self, source, ref, date, message):
        stats = self.coverage[source]
        date = instant(date)
        if not self.args.start <= date < self.args.end:
            return
        text = message.strip()
        if not text or GENERATED.search(text) or PRIVATE.search(text):
            stats['excluded'] += 1
            return
        # Exact mirrors only. Identical replies in independent threads count separately.
        key = (source, ref, date)
        if key in self.rows:
            stats['duplicates'] += 1
            return
        stats['eligible'] += 1
        self.rows[key] = dict(source=source, ref=ref, utc=date.isoformat(), cue=bool(CUE.search(text)))

    def files(self, source, folder):
        stats = self.coverage.setdefault(source, Counter())
        if folder.is_symlink() or not folder.is_dir():
            stats['missing'] += 1
            return
        for path in sorted(folder.glob('**/*.jsonl' if source == 'codex' else '*.jsonl')):
            if path.is_symlink() or 'subagents' in path.parts:
                continue
            try:
                with path.open('rb') as stream:
                    stats['files'] += 1
                    stats[folder.name if source == 'codex' else 'project_logs'] += 1
                    if source == 'codex':
                        header = json.loads(next(stream, b'{}'))
                        if header['type'] != 'session_meta':
                            raise ValueError
                        meta = header['payload']
                        if (meta.get('cwd') != self.args.cwd or str(meta.get('originator', '')).lower().startswith('bb')
                                or meta.get('parent_thread_id') or meta.get('forked_from_id')
                                or meta.get('source') not in ('cli', 'vscode')):
                            stats['out_of_scope'] += 1
                            continue
                        # Some versions store both representations of the same turn.
                        use_events = has_user_events(stream, self.args.cwd)
                        stream.seek(0)
                        next(stream)
                    for n, line in enumerate(stream, 2 if source == 'codex' else 1):
                        try:
                            row = json.loads(line)
                            if source == 'codex' and row.get('type') == 'turn_context':
                                if row['payload'].get('cwd', self.args.cwd) != self.args.cwd:
                                    stats['scope_changed'] += 1
                                    break
                            if source == 'codex' and use_events and row.get('type') == 'response_item':
                                continue
                            message = local(source, row, self.args.cwd)
                            if message:
                                if source == 'claude' and not (row.get('promptSource') or row.get('turnOrigin')):
                                    if self.args.start <= instant(row['timestamp']) < self.args.end:
                                        stats['unknown_author'] += 1
                                    continue
                                self.add(source, f'{path.name}:{n}', row['timestamp'], message)
                        except BAD:
                            stats['errors'] += 1
            except BAD:
                stats['errors'] += 1

    def bb(self, project):
        stats = self.coverage['bb'] = Counter()
        seen = set()
        try:
            offset = 0
            while True:
                page = bb('list', '--project', project, '--include-archived', '--limit', '100', '--offset', str(offset))
                if not page:
                    break
                offset += len(page)
                for thread in page:
                    tid = thread['id']
                    if tid in seen:
                        raise ValueError
                    seen.add(tid)
                    if (thread['projectId'] != project or thread.get('parentThreadId')
                            or thread.get('sourceThreadId') or thread.get('originPluginId')):
                        stats['out_of_scope'] += 1
                        continue
                    if instant(thread['createdAt']) >= self.args.end:
                        continue
                    stats['archived' if thread.get('archivedAt') else 'active'] += 1
                    try:
                        self.log(tid)
                    except BAD:
                        stats['errors'] += 1
        except BAD:
            stats['errors'] += 1

    def log(self, tid):
        seq = 0
        while True:
            page = bb('log', tid, '--limit', '100', '--after-seq', str(seq))
            if not page:
                return
            for event in page:
                if event['seq'] <= seq or event['threadId'] != tid:
                    raise ValueError
                seq = event['seq']
                if event['type'] != 'client/turn/requested':
                    continue
                data = event['data']
                if (data.get('initiator') == 'user' and data.get('senderUserId')
                        and not data.get('senderThreadId')
                        and data.get('systemMessageKind') in (None, 'unlabeled')):
                    self.add('bb', f'{tid}#msg={seq}', event['createdAt'], body(data['input'], allow_local_image=True))

    def report(self):
        rows = sorted(self.rows.values(), key=lambda r: (r['utc'], r['source'], r['ref']))
        if self.args.cues_first:
            rows.sort(key=lambda r: not r['cue'])
            return dict(coverage=self.coverage, sample=rows[:self.args.limit])
        size = min(len(rows), self.args.limit)
        sample = [rows[(2*i+1)*len(rows)//(2*size)] for i in range(size)]
        return dict(coverage=self.coverage, sample=sample)


def bb(*args):
    page = json.loads(subprocess.check_output(['bb', 'thread', *args, '--json'],
                                              stderr=subprocess.DEVNULL, timeout=60))
    if not isinstance(page, list):
        raise ValueError
    return page


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('start', type=instant)
    parser.add_argument('end', type=instant)
    parser.add_argument('--cwd')
    parser.add_argument('--codex', type=Path)
    parser.add_argument('--claude', type=Path)
    parser.add_argument('--bb-project')
    parser.add_argument('--cues-first', action='store_true')
    parser.add_argument('--limit', type=int, default=40)
    args = parser.parse_args()
    if args.start >= args.end or not 1 <= args.limit <= 200:
        parser.error('use increasing timestamps with offsets and a limit of 1..200')
    if not (args.bb_project or args.codex or args.claude) or ((args.codex or args.claude) and not args.cwd):
        parser.error('choose sources and give --cwd for local logs')
    index = Index(args)
    if args.bb_project:
        index.bb(args.bb_project)
    if args.codex:
        for folder in ('sessions', 'archived_sessions'):
            index.files('codex', args.codex / folder)
    if args.claude:
        index.files('claude', args.claude)
    print(json.dumps(index.report(), indent=2))


if __name__ == '__main__':
    main()
