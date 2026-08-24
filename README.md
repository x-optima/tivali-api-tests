# Тесты API JSONPlaceholder

Набор автоматизированных тестов на pytest для ресурса `/posts`
сервиса [JSONPlaceholder](https://jsonplaceholder.typicode.com/).

Проверяются операции GET, POST, PUT и DELETE: код ответа, наличие ключей
в JSON и соответствие значений. Сервис имитирует хранение данных:
результаты POST, PUT и DELETE не сохраняются. Тесты независимы
и допускают повторный запуск в любом порядке.

## Установка

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Запуск

```bash
pytest tests/ -v
```

## Структура

```text
.
├── tests/
│   ├── __init__.py
│   ├── conftest.py      # фикстура Session
│   └── test_posts.py    # тесты /posts
├── requirements.txt
├── README.md
└── .gitignore
```

Фикстура `session` создаётся с областью видимости `class`.
Несколько наборов входных данных задаются через `@pytest.mark.parametrize`.
Негативный сценарий: запрос несуществующей записи, ожидаемый код 404.

## Пример вывода

```text
============================= test session starts ==============================
collected 13 items

tests/test_posts.py::TestPosts::test_get_all_posts PASSED
tests/test_posts.py::TestPosts::test_get_post_by_id[1-1] PASSED
tests/test_posts.py::TestPosts::test_get_post_by_id[50-5] PASSED
tests/test_posts.py::TestPosts::test_get_post_by_id[100-10] PASSED
tests/test_posts.py::TestPosts::test_get_missing_post[0] PASSED
tests/test_posts.py::TestPosts::test_get_missing_post[999] PASSED
tests/test_posts.py::TestPosts::test_get_missing_post[9999] PASSED
tests/test_posts.py::TestPosts::test_create_post[payload0] PASSED
tests/test_posts.py::TestPosts::test_create_post[payload1] PASSED
tests/test_posts.py::TestPosts::test_update_post[1-payload0] PASSED
tests/test_posts.py::TestPosts::test_update_post[2-payload1] PASSED
tests/test_posts.py::TestPosts::test_delete_post[1] PASSED
tests/test_posts.py::TestPosts::test_delete_post[2] PASSED

============================== 13 passed ==============================
```
