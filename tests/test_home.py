import allure
import pytest


@allure.feature("Главная страница")
@pytest.mark.smoke
def test_home_page_is_displayed(home_page, header):
    """TC-01. Главная страница отображается корректно."""
    assert home_page.title == "Demo Web Shop"
    elements = home_page.has_main_elements()
    assert all(elements.values()), f"Не все элементы видны: {elements}"
    assert header.is_logged_out()
