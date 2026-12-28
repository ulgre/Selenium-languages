import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption("--language", default="en", help="Язык интерфейса магазина")


@pytest.fixture
def browser(request):
    language = request.config.getoption("--language")
    options = webdriver.ChromeOptions()
    options.add_experimental_option("prefs", {"intl.accept_languages": language})
    with webdriver.Chrome(options=options) as driver:
        yield driver
