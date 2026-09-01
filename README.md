# QA Desk API tests

API-тесты для доски объявлений https://qa-desk.education-services.ru/

Базовый URL API: `https://qa-desk.education-services.ru/api`

## Проверяемая функциональность

| Функциональность | Запрос | Тестовый модуль | Класс |
| --- | --- | --- | --- |
| Регистрация пользователя | `POST /signup` | `tests/test_registration.py` | `TestRegistration` |
| Авторизация пользователя | `POST /signin` | `tests/test_login.py` | `TestLogin` |
| Создание объявления | `POST /create-listing` | `tests/test_create_listing.py` | `TestCreateListing` |
| Редактирование объявления | `PATCH /update-offer/{id}` | `tests/test_edit_listing.py` | `TestEditListing` |
| Удаление объявления | `DELETE /listings/{id}` | `tests/test_delete_listing.py` | `TestDeleteListing` |

Запросы на создание и редактирование объявления отправляются с типом контента
`multipart/form-data`, тело собирается через `MultipartEncoder`. Токен передаётся
в заголовке `Authorization: Bearer <access_token>`.

Токен возвращается по разным ключам: у `POST /signup` — в `access_token.access_token`,
у `POST /signin` — в `token.access_token`.

## Структура

```
api/        методы обращения к API
data/       тестовые данные, адреса запросов, модели ответов и ожидаемые сообщения сервера
helpers/    генерация уникальных данных и создание пользователя с токеном
tests/      тесты, сгруппированные по функциональности
conftest.py фикстуры предусловий и удаление созданных объявлений
```

Каждый тест создаёт своего пользователя с уникальным email (`uuid4`), поэтому тесты
независимы и могут запускаться в любом порядке и по отдельности.

## Запуск

```
cd sprint_m
pip install -r requirements.txt
pytest
```

Отчёт Allure:

```
pytest --alluredir=allure-results --clean-alluredir
allure generate allure-results -o allure-report --clean
allure open allure-report
```
