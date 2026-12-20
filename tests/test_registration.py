"""Тесты функциональности «Регистрация пользователя»."""

from helpers import (
    PASSWORD,
    enter_email,
    fill_registration_form,
    get_authorized_home_state,
    get_registration_error_state,
    logout_user,
    make_email,
    open_registration_form,
    register_new_user,
    submit_registration,
)


class TestRegistration:
    def test_new_user_registration(self, driver):
        email = make_email("registration")
        register_new_user(driver, email)

        actual_state = get_authorized_home_state(driver)
        expected_state = {
            "search_visible": True,
            "filter_visible": True,
            "avatar_visible": True,
            "user_name": "User",
            "registration_form_visible": False,
            "login_form_visible": False,
        }
        assert actual_state == expected_state

    def test_registration_with_invalid_email(self, driver):
        open_registration_form(driver)
        enter_email(driver, "invalid-email")
        submit_registration(driver)

        actual_state = get_registration_error_state(driver)
        expected_state = {
            "email_highlighted": True,
            "password_highlighted": True,
            "confirm_password_highlighted": True,
            "email_error": "Ошибка",
        }
        assert actual_state == expected_state

    def test_registration_of_existing_user(self, driver):
        email = make_email("duplicate")
        register_new_user(driver, email)
        logout_user(driver)

        open_registration_form(driver)
        fill_registration_form(driver, email, PASSWORD)
        submit_registration(driver)

        actual_state = get_registration_error_state(driver)
        expected_state = {
            "email_highlighted": True,
            "password_highlighted": True,
            "confirm_password_highlighted": True,
            "email_error": "Ошибка",
        }
        assert actual_state == expected_state
