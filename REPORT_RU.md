# Отчет о выполненной работе в ходе MLOps HW2

---

## 1. Требование 1: Локальный LLM с OpenAI-совместимым API и tool calling

### Описание

Для первой части задания была развернута локальная LLM-модель с поддержкой OpenAI-совместимого API и возможностью использования tool/function calling. Это позволило работать с моделью локально без зависимостей от облачных сервисов.

### Применяемые технологии

- **Ollama** — локальный сервис для запуска LLM-моделей
- **OpenAI API (совместимая)** — стандартный интерфейс для взаимодействия с моделями
- **Tool Calling** — возможность передачи функций моделям для структурированного взаимодействия

### Доказательства

#### Скриншот 1: Список всех загруженных моделей
![ollama_models.jpg](screenshots/screencast1_local_llm/ollama_models.jpg)

На скриншоте видны три загруженные модели:
- **qwen2.5-coder:14b** (9.0GB) — использована для реализации фичи через aider
- **qwen3:4b** (2.5GB) — альтернативная легкая модель
- **gpt-oss:20b** (13GB) — модель для демонстрации tool calling

#### Скриншот 2: Простой запрос через curl
![simple_answer.jpg](screenshots/screencast1_local_llm/simple_answer.jpg)

Базовый запрос к API:
```bash
curl -s http://127.0.0.1:11434/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen2.5-coder:14b","messages":[{"role":"user","content":"Hello"}]}'
```
Модель успешно обрабатывает стандартные chat completion запросы.

#### Скриншот 3: Взаимодействие через Ollama Web UI
![ollama_app.jpg](screenshots/screencast1_local_llm/ollama_app.jpg)

Альтернативный способ тестирования — через веб-интерфейс Ollama, где можно отправлять запросы без использования curl.

#### Скриншот 4: Использование tool/function calling
![tools_using.jpg](screenshots/screencast1_local_llm/tools_using.jpg)

Продвинутый запрос с передачей инструментов модели:
```bash
curl -s http://127.0.0.1:11434/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-oss:20b",
    "messages": [...],
    "tools": [{"type":"function","function":{...}}],
    "tool_choice": {"type":"function","function":{"name":"..."}}
  }'
```
Модель корректно распознает функции и может использовать их в своих ответах.

### Вывод по Requirement 1

✅ **Локальный LLM полностью развернут и функционален:**
- Ollama запущена на `http://127.0.0.1:11434`
- OpenAI-совместимый API доступен на `/v1/chat/completions`
- Все загруженные модели работают корректно
- Tool calling успешно демонстрируется

---

## 2. Проект: Task Board

### Описание сервиса

Разработан **Focus Board** — веб-приложение для управления задачами в скором времени. Это минималистичный, но функциональный сервис с:

- **REST API** для полного CRUD управления задачами
- **Веб-интерфейс** с простой, интуитивной визуальной организацией
- **Локальным хранилищем** на SQLite (без зависимостей от БД сервёра)
- **Приоритизацией задач** (низкий/средний/высокий)
- **Отслеживанием статуса** (выполнено/не выполнено)

### Технический стек

```
Frontend:  Jinja2 + Vanilla JS + CSS
Backend:   FastAPI + SQLAlchemy ORM
BD:        SQLite (tasks.db)
```

**Основной файл:** [app/main.py](app/main.py)  
**Структура проекта:** [README.md](README.md)

---

## 3. Реализованная фича: Endpoint для сводки по задачам

### Цель

Добавить к существующему API новый endpoint `GET /api/tasks/summary`, который возвращает агрегированную статистику по всем задачам:
- Количество выполненных и невыполненных задач
- Распределение по приоритетам (низкий/средний/высокий)

### Файлы планирования и документации

| Файл | Назначение |
|------|-----------|
| [AGENTS.md](AGENTS.md) | Методология Plan&Act для реализации фич через ИИ-агентов |
| [FEATURE_PLAN_HW2.md](FEATURE_PLAN_HW2.md) | Детальный план реализации с чек-листом шагов |
| [API.md](API.md) | Полная спецификация endpoint'ов, включая новый /api/tasks/summary |
| [CHANGELOG.md](CHANGELOG.md) | История изменений проекта по версиям |

### Ожидаемый формат ответа

```json
{
  "status_counts": {
    "done": 2,
    "not_done": 3
  },
  "priority_counts": {
    "low": 1,
    "medium": 2,
    "high": 2
  }
}
```

---

## 4. Материалы и подтверждения

### Скриншоты по реализации фичи

- До внедрения фичи: ![frontend_before.png](screenshots/screencast2_agent_workflow/frontend_before.png)
- После внедрения фичи: ![frontend_final.png](screenshots/screencast2_agent_workflow/frontend_final.png)
- Проверка endpoint через curl: ![new_feature_curl.jpg](screenshots/screencast2_agent_workflow/new_feature_curl.jpg)
- Пример работы с aider: ![aider_example.jpg](screenshots/screencast2_agent_workflow/aider_example.jpg)

### История взаимодействия с aider

- История чата: [.aider.chat.history.md](.aider.chat.history.md)
- История вводов (input): [.aider.input.history](.aider.input.history)

### Краткий результат

- Реализован endpoint `GET /api/tasks/summary` с форматом `status_counts + priority_counts`
- Фронтенд обновлен: сводка отображается и синхронизируется с текущими задачами
- Проверки качества проходят: `ruff check` и `pytest`
