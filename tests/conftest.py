import allure
import pytest
from pydantic import SecretStr

from config.settings import Settings, get_settings
from pages.components.header import Header
from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils.driver_factory import create_driver

# Маскирует email в шапке перед скриншотом
MASK_EMAIL_JS = "document.querySelectorAll('a.account').forEach(e => e.textContent = '***')"


@pytest.fixture(scope="session")
def settings() -> Settings:
    return get_settings()


@pytest.fixture
def driver(settings):
    """Новый браузер на каждый тест: тесты не зависят друг от друга."""
    browser = create_driver(settings.headless)
    yield browser
    browser.quit()


@pytest.fixture
def page_args(driver, settings):
    return driver, settings.base_url, settings.timeout


@pytest.fixture
def home_page(page_args) -> HomePage:
    page = HomePage(*page_args)
    page.open()
    return page


@pytest.fixture
def header(page_args) -> Header:
    return Header(*page_args)


@pytest.fixture
def login_page(page_args) -> LoginPage:
    return LoginPage(*page_args)


@pytest.fixture
def credentials(settings) -> tuple[SecretStr, SecretStr]:
    email, password = settings.user_email, settings.user_password
    if not email or not password or not email.get_secret_value():
        # fail, а не skip: пропуск сделал бы пайплайн ложно зелёным
        pytest.fail("Задайте USER_EMAIL и USER_PASSWORD (.env или секреты CI)", pytrace=False)
    return email, password


@pytest.fixture
def logged_in(home_page, header, login_page, credentials) -> None:
    header.go_to_login()
    login_page.log_in(*credentials)
    assert header.is_logged_in(), "Предусловие не выполнено: вход не удался"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    browser = item.funcargs.get("driver")
    if report.when in ("setup", "call") and report.failed and browser:
        try:
            browser.execute_script(MASK_EMAIL_JS)
            allure.attach(
                browser.get_screenshot_as_png(),
                name="screenshot",
                attachment_type=allure.attachment_type.PNG,
            )
        except Exception as error:  # скриншот не должен скрывать причину падения
            report.sections.append(("screenshot", f"не снят: {type(error).__name__}"))
