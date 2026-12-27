import allure
import pytest
from pydantic import SecretStr


@allure.feature("Авторизация")
@pytest.mark.e2e
def test_full_login_logout_flow(home_page, header, login_page, credentials):
    """TC-06. Полный сценарий из задания."""
    with allure.step("Главная отображается"):  # type: ignore
        assert all(home_page.has_main_elements().values())

    with allure.step("Переход на страницу входа"):  # type: ignore
        header.go_to_login()
        assert login_page.is_opened()

    with allure.step("Вход с некорректными данными"):  # type: ignore
        login_page.log_in(SecretStr("test"), SecretStr("test"))
        assert login_page.field_error()

    with allure.step("Вход с корректными данными"):  # type: ignore
        login_page.log_in(*credentials)
        assert header.is_logged_in()
        assert home_page.is_opened()

    with allure.step("Выход"):  # type: ignore
        header.log_out()
        assert header.is_logged_out()
        assert home_page.is_opened()
