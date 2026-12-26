import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class Header(BasePage):
    """Шапка сайта, общая для всех страниц."""

    LOGIN_LINK = (By.CSS_SELECTOR, ".header-links a.ico-login")
    LOGOUT_LINK = (By.CSS_SELECTOR, ".header-links a.ico-logout")
    ACCOUNT_LINK = (By.CSS_SELECTOR, ".header-links a.account")

    @allure.step("Перейти по ссылке входа")
    def go_to_login(self) -> None:
        self.click(self.LOGIN_LINK)

    @allure.step("Выйти из системы")
    def log_out(self) -> None:
        self.click(self.LOGOUT_LINK)

    def is_logged_in(self) -> bool:
        return self.is_visible(self.LOGOUT_LINK)

    def is_logged_out(self) -> bool:
        return self.is_visible(self.LOGIN_LINK) and not self.is_present_now(self.LOGOUT_LINK)

    def account_matches(self, email) -> bool:
        """Сравнение внутри метода, чтобы email не попал в вывод assert."""
        shown = self.visible(self.ACCOUNT_LINK).text.strip().lower()
        return shown == email.get_secret_value().strip().lower()
