# Sprint_5 — UI-автотесты сервиса «Доска»

Проект содержит UI-автотесты для учебного сервиса
[«Доска»](https://qa-desk.education-services.ru). Тесты написаны на Python
с использованием Selenium WebDriver и pytest и запускаются в Google Chrome
в headless-режиме.

## Что проверяется

| Тестовый модуль | Класс | Тест | Сценарий |
| --- | --- | --- | --- |
| `tests/test_registration.py` | `TestRegistration` | `test_new_user_registration` | Успешная регистрация нового пользователя |
| `tests/test_registration.py` | `TestRegistration` | `test_registration_with_invalid_email` | Регистрация с email не по маске |
| `tests/test_registration.py` | `TestRegistration` | `test_registration_of_existing_user` | Регистрация уже существующего пользователя |
| `tests/test_login.py` | `TestLogin` | `test_existing_user_login` | Вход пользователя |
| `tests/test_logout.py` | `TestLogout` | `test_user_logout` | Выход пользователя |
| `tests/test_create_listing.py` | `TestCreateListing` | `test_unauthorized_user_sees_authorization_modal` | Создание объявления неавторизованным пользователем |
| `tests/test_create_listing.py` | `TestCreateListing` | `test_authorized_user_creates_listing_visible_in_profile` | Создание объявления авторизованным пользователем и его отображение в профиле |

Всего — 7 тестов. Каждая функциональность вынесена в отдельный тестовый
модуль и отдельный класс: регистрация, вход, выход и создание объявления.

## Структура проекта

```text
Sprint_5/
├── conftest.py               # фикстура driver: запуск и завершение Chrome
├── locators.py               # все локаторы и By-стратегии
├── helpers.py                # действия с UI и снимки фактического состояния
├── pytest.ini                # настройки pytest
├── requirements.txt          # зависимости проекта
├── README.md
├── .gitignore
└── tests/
    ├── __init__.py
    ├── test_registration.py  # класс TestRegistration
    ├── test_login.py         # класс TestLogin
    ├── test_logout.py        # класс TestLogout
    └── test_create_listing.py # класс TestCreateListing
```

## Требования

- Python 3.10+ (тесты проверены на Python 3.14).
- Установленный Google Chrome (тесты проверены на Chrome 159).
- Selenium Manager, входящий в Selenium 4, сам подбирает подходящий ChromeDriver.
  Отдельно скачивать и указывать chromedriver не нужно.

## Установка

Из корневой папки проекта:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

Если команда `py` недоступна, используйте `python` или `python3`.

## Запуск тестов

```powershell
py -m pytest -v
```

Запуск отдельного модуля или класса:

```powershell
py -m pytest tests/test_registration.py -v
py -m pytest tests/test_create_listing.py::TestCreateListing -v
```

По умолчанию Chrome запускается в headless-режиме с окном 1440×1100. Чтобы
наблюдать выполнение в видимом окне браузера, уберите аргумент
`--headless=new` из `conftest.py`.

## Особенности реализации

- Каждый тест получает собственный экземпляр Chrome через фикстуру `driver`.
  После теста (в том числе после падения) фикстура вызывает `driver.quit()`.
- Тесты автономны: для сценариев входа, выхода, повторной регистрации и
  создания объявления пользователь создаётся заново внутри самого теста.
  Email генерируется с помощью `uuid4`, поэтому тесты можно запускать
  многократно и в любом порядке.
- В тестовых модулях нет локаторов, обращений к `find_element`, импортов
  `locators`/`By` и условий `if`/`else`. Вся работа с DOM инкапсулирована
  в `helpers.py`; тесты вызывают методы для действий и получения фактического
  состояния интерфейса.
- Каждый тест завершается одним сравнением `assert actual_state == expected_state`
  (или `assert actual_heading == expected_heading`). Фактическое состояние
  возвращается из `helpers.py`, ожидаемое явно описано в тесте.
- Используются только явные ожидания `WebDriverWait`; вызовов `sleep` и
  неявных ожиданий `implicitly_wait` в проекте нет.
- В коде нет `print` и закомментированного кода.
- Тесты создают реальные тестовые учётные записи и объявления на учебном
  сервисе. Это побочный эффект сценариев; отчёт о тестировании не формируется.
- После успешной регистрации или входа одностраничное приложение отображает
  главную страницу, но может сохранять в адресной строке `/regiatration` или
  `/login`. Поэтому переход на главную проверяется по видимым элементам
  главной страницы, а не по значению URL.
- В шапке имя выводится как `User.`. Проверка допускает завершающую точку,
  являющуюся элементом оформления, и сверяет само имя `User`.
- В локаторах не используются хешированные суффиксы CSS-модулей: применяются
  стабильные части имён классов, тексты, `name` и `placeholder`.
- Элементы выпадающих списков и радиокнопок реализованы кастомными
  компонентами. Dropdown открывается кнопкой со стрелкой, а состояние
  радиокнопки «Б/У» проверяется по активному классу её видимого кружка
  `radioUnput_inputActive`.
