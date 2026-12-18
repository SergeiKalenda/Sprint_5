"""Действия и снимки состояния UI сервиса «Доска» для автотестов."""

from uuid import uuid4

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import locators as loc


WAIT_TIMEOUT = 15
PASSWORD = "QaTest12345!"

LISTING_CATEGORY = "Книги"
LISTING_CITY = "Санкт-Петербург"
LISTING_PRICE = "1250"
LISTING_PRICE_DISPLAY = "1 250 ₽"
LISTING_DESCRIPTION = (
    "Учебное объявление, созданное UI-автотестом Sprint 5. Не для продажи."
)


def _wait(driver):
    return WebDriverWait(driver, WAIT_TIMEOUT)


def _is_visible(driver, locator):
    return any(element.is_displayed() for element in driver.find_elements(*locator))


def make_email(prefix):
    """Возвращает уникальный email, чтобы тесты не зависели друг от друга."""
    return f"sprint5.{prefix}.{uuid4().hex[:10]}@example.com"


def get_authorized_home_state(driver):
    """Возвращает фактические признаки главной страницы и блока пользователя."""
    wait = _wait(driver)
    user_block = wait.until(
        EC.visibility_of_element_located(loc.AUTHORIZED_USER_BLOCK)
    )
    avatar = user_block.find_element(*loc.AVATAR_BUTTON)
    user_name = user_block.find_element(*loc.USER_NAME).text.strip().rstrip(".")
    search = wait.until(EC.visibility_of_element_located(loc.HOME_SEARCH_INPUT))
    filter_button = wait.until(
        EC.visibility_of_element_located(loc.HOME_FILTER_APPLY_BUTTON)
    )
    return {
        "search_visible": search.is_displayed(),
        "filter_visible": filter_button.is_displayed(),
        "avatar_visible": avatar.is_displayed(),
        "user_name": user_name,
        "registration_form_visible": _is_visible(driver, loc.REGISTRATION_HEADING),
        "login_form_visible": _is_visible(driver, loc.LOGIN_HEADING),
    }


def get_guest_header_state(driver):
    """Возвращает фактические признаки гостевой шапки и главной страницы."""
    wait = _wait(driver)
    login_button = wait.until(
        EC.visibility_of_element_located(loc.LOGIN_REGISTRATION_BUTTON)
    )
    search = wait.until(EC.visibility_of_element_located(loc.HOME_SEARCH_INPUT))
    filter_button = wait.until(
        EC.visibility_of_element_located(loc.HOME_FILTER_APPLY_BUTTON)
    )
    return {
        "search_visible": search.is_displayed(),
        "filter_visible": filter_button.is_displayed(),
        "login_button_visible": login_button.is_displayed(),
        "user_block_count": len(driver.find_elements(*loc.AUTHORIZED_USER_BLOCK)),
        "avatar_count": len(driver.find_elements(*loc.AVATAR_BUTTON)),
        "user_name_count": len(driver.find_elements(*loc.USER_NAME)),
    }


def open_login_form(driver):
    wait = _wait(driver)
    wait.until(EC.element_to_be_clickable(loc.LOGIN_REGISTRATION_BUTTON)).click()
    wait.until(EC.visibility_of_element_located(loc.LOGIN_HEADING))


def enter_email(driver, email):
    _wait(driver).until(
        EC.visibility_of_element_located(loc.EMAIL_INPUT)
    ).send_keys(email)


def open_registration_form(driver):
    open_login_form(driver)
    wait = _wait(driver)
    wait.until(EC.element_to_be_clickable(loc.NO_ACCOUNT_BUTTON)).click()
    wait.until(EC.visibility_of_element_located(loc.REGISTRATION_HEADING))
    wait.until(EC.visibility_of_element_located(loc.CONFIRM_PASSWORD_INPUT))


def fill_registration_form(driver, email, password):
    enter_email(driver, email)
    driver.find_element(*loc.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*loc.CONFIRM_PASSWORD_INPUT).send_keys(password)


def submit_registration(driver):
    _wait(driver).until(
        EC.element_to_be_clickable(loc.REGISTER_SUBMIT_BUTTON)
    ).click()


def register_new_user(driver, email, password=PASSWORD):
    """Регистрирует нового пользователя через UI."""
    open_registration_form(driver)
    fill_registration_form(driver, email, password)
    submit_registration(driver)
    _wait(driver).until(
        EC.visibility_of_element_located(loc.AUTHORIZED_USER_BLOCK)
    )


def login_user(driver, email, password=PASSWORD):
    open_login_form(driver)
    enter_email(driver, email)
    driver.find_element(*loc.PASSWORD_INPUT).send_keys(password)
    _wait(driver).until(
        EC.element_to_be_clickable(loc.LOGIN_SUBMIT_BUTTON)
    ).click()
    _wait(driver).until(
        EC.visibility_of_element_located(loc.AUTHORIZED_USER_BLOCK)
    )


def logout_user(driver):
    wait = _wait(driver)
    wait.until(EC.element_to_be_clickable(loc.LOGOUT_BUTTON)).click()
    wait.until(EC.invisibility_of_element_located(loc.AUTHORIZED_USER_BLOCK))
    wait.until(EC.visibility_of_element_located(loc.LOGIN_REGISTRATION_BUTTON))


def prepare_authenticated_user(driver, email, password=PASSWORD):
    """Создаёт пользователя, выходит из него и входит через форму входа."""
    register_new_user(driver, email, password)
    logout_user(driver)
    login_user(driver, email, password)


def get_registration_error_state(driver):
    """Возвращает фактические признаки ошибок формы регистрации."""
    message = _wait(driver).until(
        EC.visibility_of_element_located(loc.EMAIL_ERROR_MESSAGE)
    )
    return {
        "email_highlighted": _is_visible(driver, loc.EMAIL_ERROR_WRAPPER),
        "password_highlighted": _is_visible(driver, loc.PASSWORD_ERROR_WRAPPER),
        "confirm_password_highlighted": _is_visible(
            driver, loc.CONFIRM_PASSWORD_ERROR_WRAPPER
        ),
        "email_error": message.text.strip(),
    }


def request_listing_creation_as_guest(driver):
    """Нажимает «Разместить объявление» без входа и возвращает текст заголовка."""
    wait = _wait(driver)
    wait.until(EC.element_to_be_clickable(loc.CREATE_LISTING_BUTTON)).click()
    heading = wait.until(
        EC.visibility_of_element_located(loc.AUTHORIZATION_REQUIRED_HEADING)
    )
    return heading.text.strip()


def open_create_listing_form(driver):
    wait = _wait(driver)
    wait.until(EC.element_to_be_clickable(loc.CREATE_LISTING_BUTTON)).click()
    wait.until(EC.visibility_of_element_located(loc.LISTING_NAME_INPUT))


def _select_dropdown_option(
    driver, toggle_locator, option_locator, input_locator, expected_value
):
    wait = _wait(driver)
    wait.until(EC.element_to_be_clickable(toggle_locator)).click()
    wait.until(EC.element_to_be_clickable(option_locator)).click()
    wait.until(
        lambda d: d.find_element(*input_locator).get_attribute("value")
        == expected_value
    )


def create_listing(
    driver,
    title,
    description=LISTING_DESCRIPTION,
    price=LISTING_PRICE,
):
    """Заполняет форму объявления, публикует его и ждёт возврат на главную."""
    open_create_listing_form(driver)
    wait = _wait(driver)
    wait.until(
        EC.visibility_of_element_located(loc.LISTING_NAME_INPUT)
    ).send_keys(title)

    _select_dropdown_option(
        driver,
        loc.CATEGORY_DROPDOWN_TOGGLE,
        loc.CATEGORY_BOOKS_OPTION,
        loc.CATEGORY_INPUT,
        LISTING_CATEGORY,
    )
    _select_dropdown_option(
        driver,
        loc.CITY_DROPDOWN_TOGGLE,
        loc.CITY_SAINT_PETERSBURG_OPTION,
        loc.CITY_INPUT,
        LISTING_CITY,
    )

    wait.until(
        EC.element_to_be_clickable(loc.CONDITION_USED_RADIO_CIRCLE)
    ).click()
    wait.until(EC.presence_of_element_located(loc.CONDITION_USED_RADIO_ACTIVE))

    wait.until(
        EC.visibility_of_element_located(loc.LISTING_DESCRIPTION_TEXTAREA)
    ).send_keys(description)
    wait.until(
        EC.visibility_of_element_located(loc.LISTING_PRICE_INPUT)
    ).send_keys(price)

    wait.until(EC.element_to_be_clickable(loc.PUBLISH_BUTTON)).click()
    wait.until(EC.url_to_be(loc.BASE_URL + "/"))


def open_profile(driver):
    wait = _wait(driver)
    wait.until(EC.element_to_be_clickable(loc.AVATAR_BUTTON)).click()
    wait.until(EC.visibility_of_element_located(loc.PROFILE_MY_LISTINGS_HEADING))


def _wait_for_listing_card(driver, title):
    wait = _wait(driver)

    def find_card(d):
        for card in d.find_elements(*loc.PROFILE_MY_LISTINGS_CARDS):
            title_elements = card.find_elements(*loc.LISTING_CARD_TITLE)
            if title_elements and title_elements[0].text.strip() == title:
                return card
        return False

    return wait.until(find_card)


def get_created_listing_state(driver, title):
    """Возвращает заголовок, город и цену созданной карточки из профиля."""
    card = _wait_for_listing_card(driver, title)
    return {
        "title": card.find_element(*loc.LISTING_CARD_TITLE).text.strip(),
        "city": card.find_element(*loc.LISTING_CARD_CITY).text.strip(),
        "price": card.find_element(*loc.LISTING_CARD_PRICE).text.strip(),
    }
