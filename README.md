# DevPipeline · dev

English · [Русский](README.ru.md)

Use these skills to turn a discussion into a task and, when asked, deliver a checked software change. The project keeps its own tools, required checks and release rules.

## How it works

“Let’s discuss export” stays in chat. “Do it” finds or prepares one task and starts. DevPipeline keeps a shared model and its tests together. One lead integrates separately testable outcomes, parallelizing where worthwhile and allowed. Corrections and retries continue the same task.

<!-- skl:flow -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="flow/en-dark.svg">
  <img alt="The order of work: 1. Check the goal, existing work and limits (pipeline) → 2. Create or expand one card and stop (define-task) → 3. Find or prepare the task for execution (define-task) → 4. Hand off once to a separate or watched session → 5. Choose one change or dependent stages (plan) → 6. Build the change with tests (implement, tdd) → 7. Build assigned parts and integrate them (implement-plan, implement, tdd) → 8. Edit and reread the text → 9. Prepare the pull request (pr) → 10. Review against goal and standards, run checks (code-review) → 11. Try each result using the chosen verifier (verify-app) → 12. Review and verify independently → 13. Review the code and try the result separately → 14. Check evidence, authority and automatic effects → 15. Merge the checked revision → 16. Release and check the live result → 17. Report the evidence and stopping point" src="flow/en-light.svg" width="440">
</picture>

<!-- /skl:flow -->

## Start

After installation open a fresh project chat and say “Set this project up for the dev pack.” The agent records how to work here in `docs/agents/project-settings.md` or the project's existing guide. An empty project can start locally with a private brief. A board, GitHub and CI are optional unless the project requires them. After discussion work continues in the same chat and a sub-agent reviews it independently. A fresh session opens when you ask or for substantial work in another project. You can start work alone. By default independent review is required for code and agent instructions. Without a reviewer that check stays pending unless the project explicitly allows an exception.

| You say | Result |
| --- | --- |
| “Create a task to export a report” | One new or updated card with the goal and acceptance criteria. Work waits. |
| “Write a spec for it” | More detail on the same card. Work still waits. |
| “Implement it” after discussion | The agent builds and checks it here. |
| “Hand it to a fresh session” | A separate session gets the agreement and limits once. You continue with it there. This chat stops following it. |
| “Hand it over and keep an eye on it” | A watched session does the work. Questions and the result return to this chat when supported. |
| “Show me first” | A checked result for inspection before merge |
| “Merge it” | Merge the identified change once checks pass. Release needs its own authority. |
| “Merge without releasing” | Defer release. If merging would put the change into use, stop before merging. |
| “Release it” | Release the agreed version through the project procedure and check it live |

Without a launcher you get a brief to open in a new chat. Direct assignments can start here. Without a tracker you get the card in chat or an agreed file.

An explicit hold overrides standing permission. Otherwise follow **Merge**. Without permission, show the result and wait. **After the merge** decides whether deployment is automatic, authorized separately, pending or unnecessary. A task can limit either. A project verifier can replace `verify-app`. Projects choosing the bundled GitHub merge check need Git, Python 3.9+, authenticated `gh` and GitHub Actions.

## Skills

<!-- skl:skills -->

| Skill | What it does | Author |
| --- | --- | --- |
| [pipeline](skills/pipeline/SKILL.md) | Use when asked to build, fix or resume a software change, show it for approval, merge it or release it. | [KirillSachkov](https://github.com/KirillSachkov) |
| [verify-app](skills/verify-app/SKILL.md) | Use when asked to prove that a change works in a running app, CLI or bot. | [KirillSachkov](https://github.com/KirillSachkov) |
| [pr](skills/pr/SKILL.md) | Use when drafting or revising a pull request description. | [KirillSachkov](https://github.com/KirillSachkov) |
| [retro](skills/retro/SKILL.md) | Use on request to review a past failure, prevent a confirmed process mistake, find recurring corrections across conversations (retro history), or check… | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [setup-project](skills/setup-project/SKILL.md) | Use when onboarding a repository or changing its standing rules for tracking work, verification, merge or release. | [KirillSachkov](https://github.com/KirillSachkov) |
| [implement](skills/implement/SKILL.md) | Use when assigned the build step for one agreed outcome. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [tdd](skills/tdd/SKILL.md) | Use when building or fixing behaviour test-first, practising red–green–refactor or adding integration tests. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [code-review](skills/code-review/SKILL.md) | Use when reviewing a branch, pull request or local diff for defects, missed requirements or violations of project standards. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [codebase-design](skills/codebase-design/SKILL.md) | Use when designing a module interface, choosing a seam or making behaviour easier to test and navigate. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [diagnosing-bugs](skills/diagnosing-bugs/SKILL.md) | Use when investigating incorrect results, intermittent failures or performance regressions. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [prototype](skills/prototype/SKILL.md) | Use when a design choice needs a throwaway experiment. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [improve-codebase-architecture](skills/improve-codebase-architecture/SKILL.md) | Use when surveying a codebase for structural problems or deciding where to refactor first. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [grilling](skills/grilling/SKILL.md) | Use when asked to challenge an idea, plan or decision through questions. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [research](skills/research/SKILL.md) | Use when a question needs evidence from primary sources, such as a version-specific API claim or a discrepancy between docs and code, or when it contains a… | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [domain-modeling](skills/domain-modeling/SKILL.md) | Use when resolving ambiguous domain terms, maintaining a project glossary or documenting an architectural decision in an ADR. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [grill-with-docs](skills/grill-with-docs/SKILL.md) | Use when a design interview should also update project documentation. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [define-task](skills/define-task/SKILL.md) | Use when asked to draft, record or expand a software task or specification. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [plan](skills/plan/SKILL.md) | Use when planning a software change, breaking it into stages or tickets, or deciding how to split an assigned build. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [implement-plan](skills/implement-plan/SKILL.md) | Use when assigned to execute and integrate several agreed outcomes. | [mattpocock/skills](https://github.com/mattpocock/skills) |
| [writing-for-agents](skills/writing-for-agents/SKILL.md) | Use when creating or editing skills, AGENTS.md, CLAUDE.md or other guidance an agent reads. | [mattpocock/skills](https://github.com/mattpocock/skills) |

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

Then open a new chat. The agent should see there: `pipeline`, `verify-app`, `pr`, `retro`, `setup-project`, `implement`, `tdd`, `code-review`, `codebase-design`, `diagnosing-bugs`, `prototype`, `improve-codebase-architecture`, `grilling`, `research`, `domain-modeling`, `grill-with-docs`, `define-task`, `plan`, `implement-plan`, `writing-for-agents`.

<!-- /skl:install -->

## Update

**First upgrade from the previous names with skl.** Ask the agent to migrate the installed pack as one operation. Check the source, local pack name, overrides, conflicts and pending edits first. For an unmodified `dev` installation run the following in order. Review each plan before applying. Keep the affected projects idle until the last check.

```sh
skl update KirillSachkov/dev-skills --new
skl update KirillSachkov/dev-skills --new --apply
skl pack drop dev to-spec to-tickets implement-spec
skl pack drop dev to-spec to-tickets implement-spec --apply
skl sync
skl sync --apply
skl status --check
```

Check that the update includes all three replacements before dropping the old entries. Use the actual local pack name and only the old entries still present. Preserve custom versions and unrelated changes. Update project references in the same order to `define-task`, `plan` and `implement-plan`. Check the lock and new chat for a single copy of each. The old sources stay in the library. Skip this migration on fresh installs and subsequent updates.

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
| define-task | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/define-task/LICENSE) |
| plan | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/plan/LICENSE) |
| implement-plan | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/implement-plan/LICENSE) |
| writing-for-agents | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/writing-for-agents/LICENSE) |

<!-- /skl:authors -->
