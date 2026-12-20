"""Локаторы элементов учебного сервиса «Доска»."""

from selenium.webdriver.common.by import By


BASE_URL = "https://qa-desk.education-services.ru"

# Шапка сайта
LOGIN_REGISTRATION_BUTTON = (
    By.XPATH,
    "//button[normalize-space()='Вход и регистрация']",
)
CREATE_LISTING_BUTTON = (
    By.XPATH,
    "//button[normalize-space()='Разместить объявление']",
)
LOGOUT_BUTTON = (By.XPATH, "//button[normalize-space()='Выйти']")

# Блок пользователя перед кнопкой «Разместить объявление»
AUTHORIZED_USER_BLOCK = (
    By.XPATH,
    "//button[normalize-space()='Разместить объявление']"
    "/preceding-sibling::div[contains(@class, 'flexRow')]",
)
AVATAR_BUTTON = (By.CSS_SELECTOR, "button.circleSmall")
USER_NAME = (By.CSS_SELECTOR, "h3.profileText.name")

# Главная страница
HOME_SEARCH_INPUT = (
    By.CSS_SELECTOR,
    "input[name='name'][placeholder='Я хочу купить...']",
)
HOME_FILTER_APPLY_BUTTON = (
    By.XPATH,
    "//button[@type='submit' and normalize-space()='Применить']",
)

# Модальные окна входа и регистрации
LOGIN_HEADING = (By.XPATH, "//form//h1[normalize-space()='Войти']")
EMAIL_INPUT = (By.XPATH, "//form//input[@name='email']")
PASSWORD_INPUT = (By.XPATH, "//form//input[@name='password']")
NO_ACCOUNT_BUTTON = (
    By.XPATH,
    "//form//button[normalize-space()='Нет аккаунта']",
)
LOGIN_SUBMIT_BUTTON = (
    By.XPATH,
    "//form//button[@type='submit' and normalize-space()='Войти']",
)
AUTHORIZATION_REQUIRED_HEADING = (
    By.XPATH,
    "//form//h1[normalize-space()='Чтобы разместить объявление, авторизуйтесь']",
)

# Форма регистрации
REGISTRATION_HEADING = (
    By.XPATH,
    "//form//h1[normalize-space()='Зарегистрироваться']",
)
CONFIRM_PASSWORD_INPUT = (
    By.XPATH,
    "//form//input[@name='submitPassword']",
)
REGISTER_SUBMIT_BUTTON = (
    By.XPATH,
    "//form//button[@type='submit' and normalize-space()='Создать аккаунт']",
)

# Красная рамка поля — класс input_inputError на родительском div поля
EMAIL_ERROR_WRAPPER = (
    By.XPATH,
    "//form//input[@name='email']"
    "/parent::div[contains(@class, 'input_inputError')]",
)
PASSWORD_ERROR_WRAPPER = (
    By.XPATH,
    "//form//input[@name='password']"
    "/parent::div[contains(@class, 'input_inputError')]",
)
CONFIRM_PASSWORD_ERROR_WRAPPER = (
    By.XPATH,
    "//form//input[@name='submitPassword']"
    "/parent::div[contains(@class, 'input_inputError')]",
)
EMAIL_ERROR_MESSAGE = (
    By.XPATH,
    "//form//input[@name='email']"
    "/following::span[normalize-space()='Ошибка'][1]",
)

# Форма создания объявления
LISTING_NAME_INPUT = (
    By.XPATH,
    "//form//input[@name='name' and @placeholder='Название']",
)
LISTING_DESCRIPTION_TEXTAREA = (
    By.CSS_SELECTOR,
    "form textarea[name='description']",
)
LISTING_PRICE_INPUT = (
    By.CSS_SELECTOR,
    "form input[name='price']",
)

# Dropdown «Категория»
CATEGORY_INPUT = (By.XPATH, "//form//input[@name='category']")
CATEGORY_DROPDOWN_TOGGLE = (
    By.XPATH,
    "//form//input[@name='category']/following-sibling::button",
)
CATEGORY_BOOKS_OPTION = (
    By.XPATH,
    "//div[contains(@class, 'dropDownMenu_dropMenu')]"
    "[.//input[@name='category']]"
    "//button[.//span[normalize-space()='Книги']]",
)

# RadioButton «Состояние товара»: клик выполняется по видимому кружку
CONDITION_USED_RADIO_CIRCLE = (
    By.XPATH,
    "//form//div[contains(@class, 'radioUnput_shell')]"
    "[.//label[normalize-space()='Б/У']]"
    "/div[contains(@class, 'radioUnput_input')]",
)
# Выбранное состояние виджета отмечается классом radioUnput_inputActive
CONDITION_USED_RADIO_ACTIVE = (
    By.XPATH,
    "//form//div[contains(@class, 'radioUnput_shell')]"
    "[.//label[normalize-space()='Б/У']]"
    "/div[contains(@class, 'radioUnput_inputActive')]",
)

# Dropdown «Город»
CITY_INPUT = (By.XPATH, "//form//input[@name='city']")
CITY_DROPDOWN_TOGGLE = (
    By.XPATH,
    "//form//input[@name='city']/following-sibling::button",
)
CITY_SAINT_PETERSBURG_OPTION = (
    By.XPATH,
    "//div[contains(@class, 'dropDownMenu_dropMenu')]"
    "[.//input[@name='city']]"
    "//button[.//span[normalize-space()='Санкт-Петербург']]",
)

PUBLISH_BUTTON = (
    By.XPATH,
    "//form//button[@type='submit' and normalize-space()='Опубликовать']",
)

# Профиль пользователя
PROFILE_MY_LISTINGS_HEADING = (
    By.XPATH,
    "//h1[normalize-space()='Мои объявления']",
)
PROFILE_MY_LISTINGS_CARDS = (
    By.XPATH,
    "//div[contains(@class, 'profilePage_listningBlock')]"
    "[h1[normalize-space()='Мои объявления']]"
    "//div[contains(@class, 'card')]",
)
LISTING_CARD_TITLE = (By.CSS_SELECTOR, "div.about > h2")
LISTING_CARD_CITY = (By.CSS_SELECTOR, "div.about > h3")
LISTING_CARD_PRICE = (By.CSS_SELECTOR, "div.price > h2")
