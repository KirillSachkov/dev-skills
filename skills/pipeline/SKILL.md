---
name: pipeline
description: "Use when asked to build, fix or resume a software change, show it for approval, merge it or release it. Coordinate the whole assignment through the authorized stopping point."
---

# DevPipeline

Speak the owner's language. Follow the assignment, project instructions and `docs/agents/project-settings.md` where present. Use the project's compass for trade-offs. Consult `setup-project` for missing settings. Write them only on request.

## Goal

- Discussion or planning alone – answer in chat (`plan` for plans). Leave files and trackers untouched.
- Recording alone – use `define-task` for one card and stop.
- Build – execute here, including after discussion or on a direct brief. [Hand off](new-thread.md) only as specified there. If the required handoff cannot start, return the brief and mark execution pending.
- Existing merge or release – [find the owner](new-thread.md#resume) and resume at the agreed gate.

Resolve project, user action, observable outcome, exclusions, revision and stopping point from the latest agreement, card and comments. Keep unaffected decisions when one changes. If already satisfied, show proof where requested. Otherwise choose the smallest sufficient change.

For a build, check ownership and reuse the card throughout. If missing, use `define-task` and the authorized tracker once, or a private brief without a tracker. Keep private details out of shared records.

## Work

1. Confirm base and exclusive ownership of each checkout and shared output. Claim only assigned work by local rules. Resolve conflicts first. Preserve others' work. Start [tracking](#resources) before creating resources or delegating.
2. One lead owns execution and delivery. Reread edited prose. For software [choose the path](spec.md), [target real failures](tests.md) and follow [CI](ci.md) for CI changes.
3. Try the agreed user action through its actual entry point. Check the resulting state and what must stay unchanged. Follow [PR delivery](pull-request.md) where applicable. Run all required checks on the final revision. Where allowed, assign overlapping checks once to the verifier, reuse recorded evidence and repeat when affected or required.
4. [Review](#review) with `code-review` for requirements and standards. For observable changes use the project verifier or, when free to choose, `verify-app`. If neither is installed, demonstrate each criterion safely via the public interface and report limits. A missing required verifier blocks that gate. Fix defects and recheck affected evidence.
5. [Deliver](#delivery) after required checks, independent reviews and owner decisions. Report specific blockers and continue independent work.

Within one context, start with file names and changed sections. For rechecks compare the complete reviewed and current states. Use `git diff <reviewed> HEAD` only if the earlier review covered exactly that ancestor commit. Include status, staged, unstaged and relevant untracked files. Repeat the full check for missing snapshots, changed bases, dependencies or doubt. Preserve each independent reviewer's full assigned scope.

### Review

After your checks, freeze the revision. Follow project exceptions. Launch the required read-only subagents together here (Codex `spawn_agent` with `fork_turns: "none"`, Claude Code `Agent`). Wait once. Give each the agreement, base, revision, location, checks and skill. Omit your conclusions and discussion. Require no delegation, cleanup and identification of leftovers. Separate chats only on owner request. Missing independent review stays pending even after self-checks. Continue other checks.

- Small – one reviewer covers both axes and verifies.
- Full – one reviewer covers both axes and a second verifier tries the result. Required for money, access, legal terms, personal or irreplaceable data, shared contracts, mass messages, release scripts and project additions.
- Outside software – reread prose yourself. Agent instructions need one reviewer. Compare installed copies of reviewed text with source.

Collect findings and fix accepted ones together. For small changes replay each failure yourself and record proof. For full reviews return fixes and the incremental diff to the same reviewers. Repeat only for blockers (failed criteria or harm to data, access, money or a required rule). A new blocker in round three warrants redesign. Have one reviewer check any behaviour change beyond the findings as new work. Record outstanding findings on the card and in the report.

## Resources

Follow project procedures for processes, containers, browser sessions, checkouts, reservations and sessions. With none, skip tracking. Each creator privately records task, owner and exact identity at launch. Check identity, ownership and consumers before promptly releasing unused resources. Preserve shared, active or uncertain items. Return release evidence and each leftover's owner, reason and recheck condition.

The lead tracks everyone from launch, including itself, and reconciles reports programmatically against live inventories. Take over failures and leftovers. Missing evidence or unexplained resources keep cleanup pending. Solo agents cover both roles.

## Delivery

Follow explicit limits across sessions, then project defaults and mandatory checks. Read **Merge** and **After the merge** independently. Legacy Live describes automatic merge. Draft grants no exception.

- **Show** proof and preserve the revision and required preview when requested first or merge permission is missing. Wait. Explicit holds override standing permission.
- **Merge** only the identified change with explicit or standing authority. Follow project rules and confirm the resulting revision.
- **Release** requires its own explicit or standing authority for that target, path, environment and version. Merge alone grants none. Respect pending merge decisions. [Verify live](release.md).

Before acting check automatic effects, including deployment by push or checkout update. Stop before inseparable release on merge-only requests. Hold unclear steps. Reconfirm permissions and revision before irreversible actions. Distinguish built, deployed and live-verified results.

Recheck both tips before delivery. If the base advances, assess incoming contracts, callers and checks on the combined revision even after a clean merge. Repeat affected checks and review, including when uncertain. Justify permitted reuse for independent changes.

## Ask

Use existing decisions. Ask once about unresolved product choices, scope changes or project reservations. Require owner approval before deleting or overwriting people's data, changing agreed prices, refunds or access, or removing tests protecting money, access, personal data, migrations, backup or rollback. Restore agreed access when fixing a leak. Real payments and mass mailings need explicit instructions for that action.

## Resume

Keep agreement, revision, proof, remaining work and owner recoverable in the authorized record. Check actual state before retrying. For repeats, corrections or changed ownership follow [Resume](new-thread.md#resume). Invalidate affected proof. Stop dangerous effects on data, recipients, access or money.

Compare feedback with what was agreed at the time. Apply agreed new preferences without treating them as past errors. For a confirmed miss, trace why checks passed. Within scope reproduce the failure, add the smallest effective safeguard and replay both the failure and a valid neighbour. Report any gap. Flag unrelated findings separately. Wider process changes and history reviews need their own authority.

At each stop [reconcile resources](#resources). Preserve unmerged work and recovery on failure or cancellation. After acceptance verify writer exit, captured results, ownership, consumers and merge evidence before retiring a checkout by project rules. Idle or archived status cannot prove exit.

Report once here to the owner or back to the watching caller. Lead with the outcome, where to try it, concise proof, gaps and any decision needed. Keep details on the existing card. Mark waiting or close only by tracker rules at the agreed point.
