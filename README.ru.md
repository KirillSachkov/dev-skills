# dev

[English](README.md) · Русский

Скиллы, с которыми один агент ведёт изменение программы от твоих слов до выпуска. Ты говоришь, что должно работать. Агент записывает задачу, пишет код с тестами, отдаёт его на ревью и проверку в работающей программе агентам, которые этот код не писали, и останавливается перед слиянием, пока ты не разрешишь. Потом вливает и выпускает.

Бери, если код в проекте пишут в основном агенты и ты хочешь одинаковый порядок работы во всех проектах, не читая каждую правку.

## Как идёт работа

<!-- skl:flow -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="flow/ru-dark.svg">
  <img alt="Порядок работы: 1. Записать задачу: что должно работать (pipeline) → 2. Написать спеку и разбить её на тикеты (pipeline, to-spec, to-tickets) → 3. Изменить текст и перечитать правку (pipeline) → 4. Написать тест, потом код (implement, implement-spec, tdd) → 5. Запустить программу и попробовать изменение → 6. Прочитать код свежим взглядом (code-review) → 7. Прогнать все проверки, открыть PR, если он в проекте принят (pr) → 8. Прочитать код и попробовать изменение в программе (verify-app) → 9. Доказать в работающей программе, что всё работает (verify-app) → 10. Решить, не нужен ли всё же твой ответ (owner-gate) → 11. Посмотреть результат и сказать «вливай» → 12. Влить в главную ветку → 13. Выпустить и проверить там, где этим пользуются → 14. Закрыть задачу, прибрать за собой и отчитаться" src="flow/ru-light.svg" width="440">
</picture>

<!-- /skl:flow -->

## Начало

Поставь скиллы, открой в проекте новый чат и скажи:

> Настрой этот проект под пак dev.

Агент осмотрит проект и одним сообщением предложит, как здесь работать: что проверять, как запускать программу, как выпускать, что решаешь только ты. Ответы он запишет в `docs/agents/`. Дальше:

| Говоришь | Чем закончится |
| --- | --- |
| «Сделай …» | Готово и проверено, но не влито: агент показывает результат и ждёт тебя |
| «Сделай и вливай» | Влито, выпущено и проверено там, где этим пользуются |
| «Вливай» о готовой работе | То же самое |
| «Влей, но не выпускай» | Влито, выпуск ждёт |

Кто разрешает слияние и что идёт после него, записано в первых двух строках `docs/agents/project-settings.md`. Попроси агента поменять их для одного проекта.

- Работу на один PR делает один агент. Большая становится спекой с билетами, каждый билет пишет агент с чистым контекстом.
- Нужны Git и задачи в GitHub Issues с командой `gh`. Проект без PR и без CI тоже подойдёт.
- Две программы названы, но не обязательны: [Task Kit](https://github.com/KirillSachkov/task-kit) держит правила задач одинаковыми во всех проектах, [Herdr Kit](https://github.com/KirillSachkov/herdr-kit) открывает новый тред для работы.

## Скиллы

<!-- skl:skills -->

| Скилл | Что делает | Автор |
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

## Установка

<!-- skl:install -->

**Через агента.** Отправь ему это в проекте, которому нужны скиллы:

```text
Прочитай https://github.com/KirillSachkov/dev-skills и поставь скиллы оттуда в этот проект. Сначала покажи, что изменится.
```

**Через [skl](https://github.com/KirillSachkov/skill-library/blob/main/README.ru.md).** Команда держит скиллы всех агентов и проектов в одной папке и приносит обновления. Запускай в папке проекта, который лежит в Git; без `--apply` команда только показывает план:

```sh
skl add . KirillSachkov/dev-skills --apply         # в этот проект
skl add global KirillSachkov/dev-skills --apply    # для всех проектов этого компьютера
```

Команды `skl` ещё нет? Ей нужны Git и Node.js 20 или новее:

```sh
npm install -g https://github.com/KirillSachkov/skill-library/releases/latest/download/skill-library.tgz
skl init --apply
```

**Без skl.** Хватит Git и Node.js:

```sh
npx -y skills add KirillSachkov/dev-skills --skill "*" -y       # в этот проект
npx -y skills add KirillSachkov/dev-skills --skill "*" -g -y    # для всех проектов этого компьютера
```

Затем открой новый чат. Агент должен видеть там: `pipeline`, `verify-app`, `owner-gate`, `pr`, `retro`, `setup-project`, `implement`, `tdd`, `code-review`, `codebase-design`, `diagnosing-bugs`, `prototype`, `improve-codebase-architecture`, `grilling`, `research`, `domain-modeling`, `grill-with-docs`, `to-spec`, `to-tickets`, `implement-spec`, `wayfinder`, `writing-for-agents`.

<!-- /skl:install -->

## Обновление

<!-- skl:update -->

Через `skl`: первая команда показывает новое, остальные его берут. Твои правки останутся.

```sh
skl update
skl update --apply    # с --new возьмёт и скиллы, которые появились в паке
skl sync --apply
```

Без `skl`, в проекте. Для скиллов всех проектов вместо этого повтори установку.

```sh
npx -y skills update -p -y --discover
```

<!-- /skl:update -->

## Авторы и лицензия

<!-- skl:authors -->

Пак: [KirillSachkov](https://github.com/KirillSachkov), [MIT](LICENSE).

Чужие скиллы остаются под лицензиями своих авторов:

| Скилл | Автор | Лицензия |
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
