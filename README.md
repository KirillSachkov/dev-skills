# dev

English · [Русский](README.ru.md)

Use these skills to turn a discussion into a task and, when asked, deliver a checked software change. The project keeps its own tools, required checks and release rules.

## How it works

<!-- skl:flow -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="flow/en-dark.svg">
  <img alt="The order of work: 1. Identify the goal, existing work and limits (pipeline) → 2. Create or expand one card and stop (to-spec) → 3. Hand off once to a fresh session → 4. Identify outcomes and dependencies (to-tickets) → 5. Build the change with tests (implement, tdd) → 6. Build assigned parts and integrate them (implement-spec, implement, tdd) → 7. Edit and reread the text → 8. Prepare the pull request (pr) → 9. Review against goal and standards, run checks (code-review) → 10. Try each result using the chosen verifier (verify-app) → 11. Review and verify independently → 12. Separate standards, spec and verification reviews → 13. Check evidence, authority and automatic effects → 14. Merge the checked revision → 15. Release and check the live result → 16. Return evidence and stopping point to the origin" src="flow/en-light.svg" width="440">
</picture>

<!-- /skl:flow -->

## Start

After installation open a fresh project chat and say “Set this project up for the dev pack.” The agent records how to work here in `docs/agents/project-settings.md` or the project's existing guide. An empty project can start locally with a private brief. A board, GitHub and CI are optional unless the project requires them. Use a fresh session after discussion unless asked to stay. You can start work alone. By default independent review is required for code and agent instructions. Without a reviewer that check stays pending unless the project explicitly allows an exception.

| You say | Result |
| --- | --- |
| “Create a task to export a report” | One new or updated card with the goal and acceptance criteria. Work waits. |
| “Write a spec for it” | More detail on the same card. Work still waits. |
| “Implement it” after discussion | A fresh session gets the agreement and limits once. Questions and evidence return to this chat when supported. |
| “Show me first” | A checked result for inspection before merge |
| “Merge it” | Merge the identified change once checks pass. Release needs its own authority. |
| “Merge without releasing” | Defer release. If merging would put the change into use, stop before merging. |
| “Release it” | Release the agreed version through the project procedure and check it live |

Without a launcher you get a brief to open in a new chat. Say “do it here” to stay. Direct assignments can start here. Without a tracker you get the card in chat or an agreed file.

An explicit hold overrides standing permission. Otherwise follow **Merge**. Without permission, show the result and wait. **After the merge** decides whether deployment is automatic, authorized separately, pending or unnecessary. A task can limit either. A project verifier can replace `verify-app`. Projects choosing the bundled GitHub merge check need Git, Python 3.9+, authenticated `gh` and GitHub Actions.

## Skills

<!-- skl:skills -->

| Skill | What it does | Author |
| --- | --- | --- |
| [pipeline](skills/pipeline/SKILL.md) | Deliver a software change, resume it or act on reviewed work. | [KirillSachkov](https://github.com/KirillSachkov) |
| [verify-app](skills/verify-app/SKILL.md) | Check promised behaviour in the running program at a known revision. | [KirillSachkov](https://github.com/KirillSachkov) |
| [pr](skills/pr/SKILL.md) | Use when writing a PR body. | [KirillSachkov](https://github.com/KirillSachkov) |
| [retro](skills/retro/SKILL.md) | Review a coding session and suggest improvements to the agent's environment. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [setup-project](skills/setup-project/SKILL.md) | Configure a software project for dev or change its delivery, checks or verification settings. | [KirillSachkov](https://github.com/KirillSachkov) |
| [implement](skills/implement/SKILL.md) | Build an assigned change from a brief, task or spec. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [tdd](skills/tdd/SKILL.md) | Test-driven development. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [code-review](skills/code-review/SKILL.md) | Review a branch, PR or working changes against both project standards and the agreed result. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [codebase-design](skills/codebase-design/SKILL.md) | Shared vocabulary for designing deep modules. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [diagnosing-bugs](skills/diagnosing-bugs/SKILL.md) | Diagnose a hard bug or performance regression. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [prototype](skills/prototype/SKILL.md) | Build a throwaway prototype to test a design question about behaviour or UI. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [improve-codebase-architecture](skills/improve-codebase-architecture/SKILL.md) | Find costly seams in a codebase and recommend where deeper modules would improve testability and maintenance. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [grilling](skills/grilling/SKILL.md) | Stress-test a plan, idea or decision when the user requests a design interview. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [research](skills/research/SKILL.md) | Investigate a question using primary sources. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [domain-modeling](skills/domain-modeling/SKILL.md) | Build and sharpen a project's domain model. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [grill-with-docs](skills/grill-with-docs/SKILL.md) | Interview the user about a design and document agreed terms and decisions when requested. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [to-spec](skills/to-spec/SKILL.md) | Record or expand one task or spec from the discussion. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [to-tickets](skills/to-tickets/SKILL.md) | Split an agreed goal into independently verifiable slices and identify blockers. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [implement-spec](skills/implement-spec/SKILL.md) | Integrate assigned parts of a spec into one checked result. | [mattpocock/skills](https://github.com/mattpocock/skills) |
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

Then open a new chat. The agent should see there: `pipeline`, `verify-app`, `pr`, `retro`, `setup-project`, `implement`, `tdd`, `code-review`, `codebase-design`, `diagnosing-bugs`, `prototype`, `improve-codebase-architecture`, `grilling`, `research`, `domain-modeling`, `grill-with-docs`, `to-spec`, `to-tickets`, `implement-spec`, `writing-for-agents`.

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
| writing-for-agents | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/writing-for-agents/LICENSE) |

<!-- /skl:authors -->
