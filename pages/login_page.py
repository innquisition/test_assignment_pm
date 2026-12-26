import allure
from pydantic import SecretStr
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    PATH = "/login"

    EMAIL_INPUT = (By.ID, "Email")
    PASSWORD_INPUT = (By.ID, "Password")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "input.login-button")
    SUMMARY_ERROR = (By.CSS_SELECTOR, ".validation-summary-errors")
    FIELD_ERROR = (By.CSS_SELECTOR, ".field-validation-error")

    @allure.step("Ввести учётные данные и нажать кнопку входа")
    def log_in(self, email: SecretStr, password: SecretStr) -> None:
        self.type_secret(self.EMAIL_INPUT, email)
        self.type_secret(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)

    def is_opened(self) -> bool:
        return self.is_visible(self.SUBMIT_BUTTON)

    def summary_error(self) -> str:
        return self.visible(self.SUMMARY_ERROR).text

    def field_error(self) -> str:
        return self.visible(self.FIELD_ERROR).text
