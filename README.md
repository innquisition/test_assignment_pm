# UI-автотесты Demo Web Shop

Проверка главной страницы, входа и выхода на https://demowebshop.tricentis.com.
Python 3.12, Pytest, Selenium 4, Page Object Model, Allure, GitHub Actions.

[![UI tests](https://github.com/innquisition/test_assignment_pm/actions/workflows/ui-tests.yml/badge.svg)](https://github.com/innquisition/test_assignment_pm/actions/workflows/ui-tests.yml)

## Результаты
- [Отчёт о тестировании](docs/TEST_REPORT.md)
- [Тест-кейсы, предположения и ограничения](docs/TEST_DOCUMENTATION.md)

## Структура
```
config/           настройки и секреты из окружения
pages/            page-объекты (components/header.py — общая шапка)
tests/            тесты и фикстуры
utils/            создание браузера
docs/             документация и отчёт
.github/          пайплайн
run_tests.command запуск docker на mac через finder
```

## Установка
Нужны Python 3.12 и Google Chrome.

1. Зарегистрируйте тестовый аккаунт на сайте (Register). Используйте отдельный пароль.
2. Выполните:
```bash
python3.12 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # Windows: copy .env.example .env
```
3. Впишите в `.env` `USER_EMAIL` и `USER_PASSWORD`.

## Запуск
```bash
pytest                    # все тесты
pytest -m smoke           # только smoke
HEADLESS=false pytest     # с окном браузера (PowerShell: $env:HEADLESS="false")
```

## Отчёты
- `reports/report.html` открывается в браузере;
- `reports/junit.xml` для CI;
- `allure serve reports/allure-results` (нужен отдельно установленный Allure CLI).

## CI/CD
1. Запушьте проект в репозиторий GitHub.
2. Settings → Secrets and variables → Actions: добавьте `USER_EMAIL` и `USER_PASSWORD`.
3. Запуск: push в `main`, pull request, ежедневно в 05:00 UTC, вручную (вкладка Actions).
4. Отчёты лежат в артефакте `test-reports`.

## Запуск в Docker
Нужны Docker и заполненный `.env`.
```bash
docker build -t ui-tests .
docker run --rm -v "$PWD/.env:/app/.env:ro" -v "$PWD/reports:/app/reports" ui-tests
```

## Секреты
- `.env` в `.gitignore`; в CI используются GitHub Secrets.
- Значения обёрнуты в `SecretStr`, трейсбеки короткие, email на скриншотах замаскирован.
- GitHub маскирует секреты в логах, но не внутри артефактов: не включайте
  `--showlocals`, `--tb=long` и DEBUG-логи Selenium.
- Локальная защита от случайного коммита: `pip install pre-commit && pre-commit install`.

## Развитие (пока не реализовано)
- ИИ-агент для разбора упавших тестов по `junit.xml`; правила для агентов в `AGENTS.md`.
- Параллельный запуск и другие браузеры.
