# dev

English · [Русский](README.ru.md)

Skills that let one agent carry a change of your program from your words to a released result. You say what should work. The agent files the task, writes the code with tests, has it reviewed and tried in the running program by agents that did not write it, and stops before the merge until you allow it. Then it merges and releases.

Take it when agents write most of the code in a project and you want the same order of work in every project, without reading each diff yourself.

## How it works

<!-- skl:flow -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="flow/en-dark.svg">
  <img alt="The order of work: 1. Write down what should work (pipeline) → 2. Write a spec and split it into tickets (pipeline, to-spec, to-tickets) → 3. Change the text and read the edit (pipeline) → 4. Write a test, then the code (implement, implement-spec, tdd) → 5. Start the program and try the change → 6. Read the code with fresh eyes (code-review) → 7. Run every check; with a PR the program is tried meanwhile (pr) → 8. Read the code and try the change in the program (verify-app) → 9. Prove in the running program that all of it works (verify-app) → 10. Judge whether your answer is still needed (owner-gate) → 11. Look at the result and say “merge it” → 12. Merge into the main branch → 13. Release and check it where people use it → 14. Close the task, clean up and report" src="flow/en-light.svg" width="440">
</picture>

<!-- /skl:flow -->

## Start

Install the skills, open a new chat in the project and say:

> Set this project up for the dev pack.

The agent looks at the project and proposes in one message how to work here: what to check, how to start the program, how to release it, what only you decide. It writes the answers into `docs/agents/`. After that:

| You say | How it ends |
| --- | --- |
| “Do …” | Finished and tried, not merged: the agent shows it and waits for you |
| “Do … and merge it” | Merged, released and checked where people use it |
| “Merge it” about finished work | The same |
| “Merge it, do not release yet” | Merged, the release waits |

Who allows a merge and what follows it are the first two rows of `docs/agents/project-settings.md`; ask the agent to change them for one project.

- Work that fits one pull request is done by one agent. Larger work becomes a spec with tickets, and each ticket is built by an agent with a fresh context.
- The texts quote the owner's phrases in Russian, such as «сделай» (do) and «вливай» (merge). Say them in your own language.
- It expects Git and tasks in GitHub Issues with the `gh` command. A project without pull requests or CI works too.
- Two programs are named and not required: [Task Kit](https://github.com/KirillSachkov/task-kit) keeps the rules of tasks the same in all projects, [Herdr Kit](https://github.com/KirillSachkov/herdr-kit) opens a new thread for the work.

## Skills

<!-- skl:skills -->

| Skill | What it does | Author |
| --- | --- | --- |
| [pipeline](skills/pipeline/SKILL.md) | Carry a change of this project's program, not of the content it holds, from the owner's words to a delivered or released result. | [KirillSachkov](https://github.com/KirillSachkov) |
| [verify-app](skills/verify-app/SKILL.md) | Prove in the running program that a finished change works for its user, and report a verdict with evidence. | [KirillSachkov](https://github.com/KirillSachkov) |
| [owner-gate](skills/owner-gate/SKILL.md) | Decide whether a finished change needs the owner before it is delivered. | [KirillSachkov](https://github.com/KirillSachkov) |
| [pr](skills/pr/SKILL.md) | Use when writing a PR body. | [KirillSachkov](https://github.com/KirillSachkov) |
| [retro](skills/retro/SKILL.md) | Conduct a retrospective on a coding session. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [setup-project](skills/setup-project/SKILL.md) | Set a software project up for the `dev` pack: facts, delivery, checks, verification, entry in AGENTS.md. | [KirillSachkov](https://github.com/KirillSachkov) |
| [implement](skills/implement/SKILL.md) | Implement a piece of work based on a spec or set of tickets. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [tdd](skills/tdd/SKILL.md) | Test-driven development. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [code-review](skills/code-review/SKILL.md) | Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding… | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [codebase-design](skills/codebase-design/SKILL.md) | Shared vocabulary for designing deep modules. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [diagnosing-bugs](skills/diagnosing-bugs/SKILL.md) | Diagnosis loop for hard bugs and performance regressions. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [prototype](skills/prototype/SKILL.md) | Build a throwaway prototype to answer a design question. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [improve-codebase-architecture](skills/improve-codebase-architecture/SKILL.md) | Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [grilling](skills/grilling/SKILL.md) | Grill the user relentlessly about a plan, decision, or idea. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [research](skills/research/SKILL.md) | Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [domain-modeling](skills/domain-modeling/SKILL.md) | Build and sharpen a project's domain model. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [grill-with-docs](skills/grill-with-docs/SKILL.md) | A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [to-spec](skills/to-spec/SKILL.md) | Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [to-tickets](skills/to-tickets/SKILL.md) | Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker… | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [implement-spec](skills/implement-spec/SKILL.md) | Implement the result of /to-spec and /to-tickets in code. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [wayfinder](skills/wayfinder/SKILL.md) | Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time… | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [writing-for-agents](skills/writing-for-agents/SKILL.md) | Writing documents for agents. | [mattpocock/skills](https://github.com/mattpocock/skills) |

<!-- /skl:skills -->

## Install

<!-- skl:install -->

**With your agent.** Send it this in the project that needs the skills:

```text
Read https://github.com/KirillSachkov/dev-skills and install its skills into this project. Show me what will change first.
```

**With [skl](https://github.com/KirillSachkov/skill-library).** It keeps the skills of all your agents and projects in one folder and brings their updates. Run it in the folder of a project that is in Git; without `--apply` a command only shows its plan:

```sh
skl add . KirillSachkov/dev-skills --apply         # into this project
skl add global KirillSachkov/dev-skills --apply    # for all projects of this computer
```

There is no `skl` yet? It needs Git and Node.js 20 or newer:

```sh
npm install -g https://github.com/KirillSachkov/skill-library/releases/latest/download/skill-library.tgz
skl init --apply
```

**Without skl.** Git and Node.js are enough:

```sh
npx -y skills add KirillSachkov/dev-skills --skill "*" -y       # into this project
npx -y skills add KirillSachkov/dev-skills --skill "*" -g -y    # for all projects of this computer
```

Then open a new chat. The agent should see there: `pipeline`, `verify-app`, `owner-gate`, `pr`, `retro`, `setup-project`, `implement`, `tdd`, `code-review`, `codebase-design`, `diagnosing-bugs`, `prototype`, `improve-codebase-architecture`, `grilling`, `research`, `domain-modeling`, `grill-with-docs`, `to-spec`, `to-tickets`, `implement-spec`, `wayfinder`, `writing-for-agents`.

<!-- /skl:install -->

## Update

<!-- skl:update -->

With `skl`: the first command shows what is new, the others take it. Your own edits stay.

```sh
skl update
skl update --apply    # with --new it also takes the skills that have appeared in the pack
skl sync --apply
```

Without `skl`, in the project. For the skills of all projects repeat the installation instead.

```sh
npx -y skills update -p -y --discover
```

<!-- /skl:update -->

## Authors and license

<!-- skl:authors -->

The pack: [KirillSachkov](https://github.com/KirillSachkov), [MIT](LICENSE).

The skills of other authors keep their licenses:

| Skill | Author | License |
| --- | --- | --- |
| retro | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/retro/LICENSE) |
| implement | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/implement/LICENSE) |
| tdd | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/tdd/LICENSE) |
| code-review | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/code-review/LICENSE) |
| codebase-design | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/codebase-design/LICENSE) |
| diagnosing-bugs | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/diagnosing-bugs/LICENSE) |
| prototype | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/prototype/LICENSE) |
| improve-codebase-architecture | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/improve-codebase-architecture/LICENSE) |
| grilling | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/grilling/LICENSE) |
| research | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/research/LICENSE) |
| domain-modeling | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/domain-modeling/LICENSE) |
| grill-with-docs | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/grill-with-docs/LICENSE) |
| to-spec | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/to-spec/LICENSE) |
| to-tickets | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/to-tickets/LICENSE) |
| implement-spec | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/implement-spec/LICENSE) |
| wayfinder | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/wayfinder/LICENSE) |
| writing-for-agents | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/writing-for-agents/LICENSE) |

<!-- /skl:authors -->
