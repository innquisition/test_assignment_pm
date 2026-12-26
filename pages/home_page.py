from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):
    LOGO = (By.CSS_SELECTOR, ".header-logo img")
    SEARCH_INPUT = (By.ID, "small-searchterms")
    TOP_MENU = (By.CSS_SELECTOR, "ul.top-menu")

    def has_main_elements(self) -> dict[str, bool]:
        return {
            "logo": self.is_visible(self.LOGO),
            "search": self.is_visible(self.SEARCH_INPUT),
            "menu": self.is_visible(self.TOP_MENU),
        }

    def is_opened(self) -> bool:
        return self.driver.current_url.rstrip("/") == self.base_url
