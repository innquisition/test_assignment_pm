import os

from selenium import webdriver


def create_driver(headless: bool) -> webdriver.Chrome:
    """Chrome локально, Chromium в Docker."""
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    if os.getenv("CHROME_NO_SANDBOX") == "true":
        # только для контейнера
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    service = webdriver.ChromeService(
        executable_path=os.getenv("CHROMEDRIVER_PATH"))
    return webdriver.Chrome(options=options, service=service)
