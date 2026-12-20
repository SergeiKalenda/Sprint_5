"""Общие фикстуры проекта Sprint_5."""

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import locators as loc
from helpers import WAIT_TIMEOUT


@pytest.fixture
def driver():
    """Поднимает отдельный экземпляр Chrome для теста и закрывает его после."""
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1100")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-first-run")
    options.add_argument("--no-default-browser-check")

    browser = webdriver.Chrome(options=options)
    try:
        browser.set_page_load_timeout(30)
        browser.get(loc.BASE_URL)
        WebDriverWait(browser, WAIT_TIMEOUT).until(
            EC.visibility_of_element_located(loc.HOME_SEARCH_INPUT)
        )
        yield browser
    finally:
        browser.quit()
