"""Тесты функциональности «Создание объявления»."""

from uuid import uuid4

from helpers import (
    LISTING_CITY,
    LISTING_PRICE_DISPLAY,
    create_listing,
    get_created_listing_state,
    make_email,
    open_profile,
    prepare_authenticated_user,
    request_listing_creation_as_guest,
)


class TestCreateListing:
    def test_unauthorized_user_sees_authorization_modal(self, driver):
        actual_heading = request_listing_creation_as_guest(driver)
        expected_heading = "Чтобы разместить объявление, авторизуйтесь"
        assert actual_heading == expected_heading

    def test_authorized_user_creates_listing_visible_in_profile(self, driver):
        email = make_email("listing")
        prepare_authenticated_user(driver, email)
        title = f"Автотест Sprint 5 — {uuid4().hex[:8]}"

        create_listing(driver, title)
        open_profile(driver)

        actual_state = get_created_listing_state(driver, title)
        expected_state = {
            "title": title,
            "city": LISTING_CITY,
            "price": LISTING_PRICE_DISPLAY,
        }
        assert actual_state == expected_state
