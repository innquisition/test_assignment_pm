from selenium import webdriver


def create_driver(headless: bool) -> webdriver.Chrome:
    """Chrome; подходящий драйвер скачивает Selenium Manager."""
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    return webdriver.Chrome(options=options)
