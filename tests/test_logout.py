"""Тесты функциональности «Logout пользователя»."""

from helpers import (
    get_guest_header_state,
    logout_user,
    make_email,
    prepare_authenticated_user,
)


class TestLogout:
    def test_user_logout(self, driver):
        email = make_email("logout")
        prepare_authenticated_user(driver, email)

        logout_user(driver)

        actual_state = get_guest_header_state(driver)
        expected_state = {
            "search_visible": True,
            "filter_visible": True,
            "login_button_visible": True,
            "user_block_count": 0,
            "avatar_count": 0,
            "user_name_count": 0,
        }
        assert actual_state == expected_state
