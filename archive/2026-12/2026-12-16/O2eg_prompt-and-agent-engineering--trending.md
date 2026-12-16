# O2eg/prompt-and-agent-engineering

来源: https://github.com/O2eg/prompt-and-agent-engineering

---

A practical guide to prompt engineering and agentic software development, from writing and evaluating prompts to guiding coding agents with specs, project instructions, and code review.

## README 摘录

# Prompt Engineering and Agentic Software Development

[English](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html) · [Русский](https://o2eg.github.io/prompt-and-agent-engineering/ru/book.html) · [Español](https://o2eg.github.io/prompt-and-agent-engineering/es/book.html) · [简体中文](https://o2eg.github.io/prompt-and-agent-engineering/zh/book.html) · [한국어](https://o2eg.github.io/prompt-and-agent-engineering/ko/book.html) · [Offline editions](dist/) · [Agent skills](skills/README.md)

<details>
<summary><strong>Русский · Промпт-инженерия и агентная разработка</strong></summary>

**Как команде быстрее выпускать функции с помощью агентов и не тратить выигранное время на переделки?**

В этом [учебнике и справочнике](https://o2eg.github.io/prompt-and-agent-engineering/ru/book.html) разобран путь от первой заявки до реализации, независимого ревью и приёмки. Разработчик может адаптировать для своего проекта правила работы агентов, навыки, сценарии проверок и промпты для ревьюеров.

![Карта тем агентной разработки с разделами о планировании задач, инженерных навыках, покрытии кода тестами и ревью](docs/screenshots/reader-ru.png)

## 16 навыков для агентов-разработчиков

В [библиотеке навыков](skills/README.md) собраны приёмы из учебника в виде инструкций для агента. Например, [`project-onboarding`](skills/project-onboarding/SKILL.md) помогает разобраться в незнакомом коде, [`test-audit`](skills/test-audit/SKILL.md) проверяет, какие ошибки пропускают тесты, а [`stabilization-review`](skills/stabilization-review/SKILL.md) помогает решить, можно ли браться за следующую функцию.

Чтобы попробовать один навык, скопируйте папку [`skills/test-audit/`](skills/test-audit/) целиком в каталог из таблицы. Путь указан от корня вашего Git-проекта. Откройте новый сеанс и напишите задачу после команды.

| Клиент | Каталог в проекте | Начало запроса |
| --- | --- | --- |
| [Codex CLI](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/` | `$test-audit` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `/test-audit` |
| [Kimi Code CLI](https://www.kimi.com/code/docs/en/kimi-code-cli/customization/skills.html) | `.agents/skills/` | `/skill:test-audit` |

> `$test-audit` К сообщению можно прикрепить до 10 файлов включительно. Какой тест упадёт, если приложение начнёт отклонять ровно 10 вложений? Покажи проверку или объясни, какой проверки не хватает. Файлы не меняй.

[Как подключить навыки для всех проектов и проверить, что клиент их видит](skills/README.md#install-and-verify-skills)

## Эффективная работа с агентами

| Инженерный вопрос | Техники и примеры |
| --- | --- |
| Когда нужны правила проекта, навык или harness? | В [`AGENTS.md`](book/ru/chapters/agent-development/06-project-harness.md) закреплены соглашения и границы модулей. [Навык (skill)](book/ru/chapters/agent-development/05-skills.md) подсказывает агенту, когда запускать проверку и чем подтвердить результат. В [примере с harness](book/ru/chapters/agent-development/growing-the-harness.md) разовые скрипты превращаются в проверки API и UI, которые агент может использовать в следующих задачах. |
| Какой объём работы поручить агенту за один раз? | В [ТЗ на одну страницу](book/ru/chapters/agent-development/03-spec-driven.md) каждое требование связано с наблюдаемым результатом. На примере [разбиения функции на инкременты](book/ru/chapters/agent-development/multi-session-changes.md) видно, что пользователь может проверить после каждой правки. |
| Когда пора приостановить разработку и провести ревью? | [Повод остановиться](book/ru/chapters/agent-development/10-code-entropy.md) возникает, когда экран обходит сервис или в коде появляется вторая реализация бизнес-правила. [Независимые ревьюеры](book/ru/chapters/agent-development/11-cross-agent-review.md) проверяют одну ревизию с разных сторон, выявляя нарушения архитектуры, регрессии и пробелы в тестах. |
| Можно ли доверять тестам, которые написал агент? | В [упражнении на Python](book/ru/chapters/agent-development/09-acceptance.md) четыре теста проходят даже с известным дефектом. Пятый воспроизводит сбой при поиске заказа и проверяет исправление по независимому эталону. |
| Как передать незавершённую задачу другому агенту? | В [протоколе сеанса](book/ru/chapters/agent-development/08-execution-patterns.md) остаются ревизия, команды, фактические результаты и открытый вопрос. Следующий агент может повторить последнюю проверку без доступа к прежней переписке. |

**Действительно ли новый навык или harness экономит усилия команды?** В книге разобрано сравнение одинаковых задач в новых сеансах. Учитываются доля работ, прошедших приёмку, число вмешательств разработчика и стоимость всех попыток, включая неудачные.

## Промпты и оценка качества приложений на базе LLM

- **Построение промпта.** На примерах [few-shot и ReAct](book/ru/chapters/fundamentals/prompting.md) видно, как образцы ответов и результаты вызова инструментов направляют модель. В [шаблоне классификации](book/ru/chapters
