from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_product_page_has_add_to_basket_button(browser):
    browser.get("https://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/")
    locator = (By.CSS_SELECTOR, "#add_to_basket_form button.btn-add-to-basket")
    buttons = WebDriverWait(browser, 15).until(EC.presence_of_all_elements_located(locator))
    assert len(buttons) == 1, f"Ожидалась одна кнопка, найдено {len(buttons)}"
    assert buttons[0].is_displayed(), "Кнопка добавления в корзину скрыта"
