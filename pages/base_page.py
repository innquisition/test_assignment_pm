from pydantic import SecretStr
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

Locator = tuple[str, str]


class BasePage:
    PATH = "/"

    def __init__(self, driver: WebDriver, base_url: str, timeout: int) -> None:
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    @property
    def url(self) -> str:
        return f"{self.base_url}{self.PATH}"

    @property
    def title(self) -> str:
        return self.driver.title

    def open(self) -> None:
        self.driver.get(self.url)

    def visible(self, locator: Locator) -> WebElement:
        return self.wait.until(
            EC.visibility_of_element_located(locator),
            message=f"Элемент не появился: {locator}",
        )

    def is_visible(self, locator: Locator) -> bool:
        try:
            self.visible(locator)
        except TimeoutException:
            return False
        return True

    def is_present_now(self, locator: Locator) -> bool:
        """Мгновенная проверка без ожидания (для проверки отсутствия)."""
        return bool(self.driver.find_elements(*locator))

    def click(self, locator: Locator) -> None:
        self.wait.until(
            EC.element_to_be_clickable(locator),
            message=f"Элемент не кликабелен: {locator}",
        ).click()

    def type_secret(self, locator: Locator, secret: SecretStr) -> None:
        element = self.visible(locator)
        element.clear()
        try:
            element.send_keys(secret.get_secret_value())
        except WebDriverException:
            # from None: исходное исключение может содержать введённое значение
            raise AssertionError(f"Не удалось ввести значение в {locator}") from None
