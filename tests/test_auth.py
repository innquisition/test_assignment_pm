import allure
import pytest
from pydantic import SecretStr

pytestmark = [allure.feature("Авторизация"), pytest.mark.auth]

LOGIN_FAILED = "Login was unsuccessful"


def test_invalid_email_format_is_rejected(home_page, header, login_page):
    """TC-02. test / test: ошибка валидации поля."""
    header.go_to_login()
    login_page.log_in(SecretStr("test"), SecretStr("test"))

    assert login_page.field_error(), "Нет сообщения об ошибке у поля Email"
    assert header.is_logged_out()


def test_unknown_user_is_rejected(home_page, header, login_page):
    """TC-03. Несуществующий пользователь: общая ошибка входа."""
    header.go_to_login()
    login_page.log_in(SecretStr("no-such-user-qa@example.com"), SecretStr("wrong-password"))

    assert LOGIN_FAILED in login_page.summary_error()
    assert header.is_logged_out()


@pytest.mark.smoke
def test_valid_login(home_page, header, login_page, credentials):
    """TC-04. Вход с корректными данными."""
    header.go_to_login()
    login_page.log_in(*credentials)

    assert header.is_logged_in()
    assert home_page.is_opened(), "Нет перенаправления на главную"
    assert header.account_matches(credentials[0]), "В шапке не тот аккаунт"


@pytest.mark.smoke
def test_logout(logged_in, home_page, header):
    """TC-05. Выход из системы."""
    header.log_out()

    assert header.is_logged_out()
    assert home_page.is_opened(), "Нет перенаправления на главную"
