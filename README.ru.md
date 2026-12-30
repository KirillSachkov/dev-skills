# dev

[English](README.md) · Русский

С этими скиллами можно оформить обсуждение в задачу, а по отдельной команде получить проверенное изменение программы. У проекта остаются свои инструменты, обязательные проверки и правила выпуска.

## Как идёт работа

<!-- skl:flow -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="flow/ru-dark.svg">
  <img alt="Порядок работы: 1. Уточнить цель, что уже сделано и что разрешено (pipeline) → 2. Создать или дополнить одну карточку и остановиться (to-spec) → 3. Один раз передать работу в новую сессию → 4. Выделить результаты и связи между ними (to-tickets) → 5. Реализовать изменение с тестами (implement, tdd) → 6. Выполнить порученные части и собрать их вместе (implement-spec, implement, tdd) → 7. Изменить и проверить текст → 8. Подготовить PR (pr) → 9. Сверить с целью и стандартами, выполнить проверки (code-review) → 10. Проверить результат способом проекта (verify-app) → 11. Независимо проверить изменение → 12. Раздельно проверить стандарты, спеку и результат → 13. Сверить доказательства, права и автоматику → 14. Влить проверенную версию → 15. Выпустить и проверить рабочую версию → 16. Вернуть в исходный чат результат и точку остановки" src="flow/ru-light.svg" width="440">
</picture>

<!-- /skl:flow -->

## Начало

После установки открой новый чат в проекте и скажи «Настрой этот проект под пак dev». Агент запишет порядок работы в `docs/agents/project-settings.md` или существующий справочник проекта. В пустом проекте можно начать локально с поручения в чате. Доска, GitHub и CI нужны только там, где их требует проект. После обсуждения реализацию принимает новая сессия, если ты не попросил остаться в текущей. Начать можно одному. Для кода и инструкций агентов по умолчанию нужна независимая проверка. Без проверяющего она останется открытой, если проект прямо не разрешает исключение.

| Говоришь | Результат |
| --- | --- |
| «Создай задачу на экспорт отчёта» | Одна новая или дополненная карточка с целью и критериями. Работа ждёт. |
| «Создай спеку по ней» | Та же карточка подробнее. Работа по-прежнему ждёт. |
| «Реализуй» после обсуждения | Новая сессия один раз получает договорённости и границы. Если клиент поддерживает возврат, вопросы и результат придут сюда. |
| «Сначала покажи» | Проверенный результат для просмотра до слияния |
| «Вливай» | Влить указанное изменение после проверок. Для выпуска нужно своё разрешение. |
| «Влей без выпуска» | Отложить выпуск. Если слияние сразу введёт изменение в работу, остановиться до слияния. |
| «Выпусти» | Выпустить согласованную версию по правилам проекта и проверить её в работе |

Если сессию нельзя открыть автоматически, ты получишь готовое поручение для нового чата. Скажи «сделай здесь», чтобы остаться. Прямое поручение можно выполнять сразу. Без трекера карточка останется в чате или согласованном файле.

«Сначала покажи» останавливает работу до слияния даже при автоматическом режиме. В остальных случаях учитывай поручение и **Merge**. Без разрешения покажи результат и дождись решения. **After the merge** определяет, произойдёт ли выпуск автоматически, разрешён ли он отдельно, ждёт решения или не нужен. Поручение может ограничить оба действия. Скилл проекта может заменить `verify-app`. Для встроенной проверки слияния на GitHub нужны Git, Python 3.9+, авторизованная команда `gh` и GitHub Actions.

## Скиллы

<!-- skl:skills -->

| Скилл | Что делает | Автор |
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

Затем открой новый чат. Агент должен видеть там: `pipeline`, `verify-app`, `pr`, `retro`, `setup-project`, `implement`, `tdd`, `code-review`, `codebase-design`, `diagnosing-bugs`, `prototype`, `improve-codebase-architecture`, `grilling`, `research`, `domain-modeling`, `grill-with-docs`, `to-spec`, `to-tickets`, `implement-spec`, `writing-for-agents`.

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
| writing-for-agents | [mattpocock/skills](https://github.com/mattpocock/skills) | [MIT](skills/writing-for-agents/LICENSE) |

<!-- /skl:authors -->
