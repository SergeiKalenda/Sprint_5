"""Тесты функциональности «Login пользователя»."""

from helpers import (
    PASSWORD,
    get_authorized_home_state,
    login_user,
    logout_user,
    make_email,
    register_new_user,
)


class TestLogin:
    def test_existing_user_login(self, driver):
        email = make_email("login")
        register_new_user(driver, email)
        logout_user(driver)

        login_user(driver, email, PASSWORD)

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
