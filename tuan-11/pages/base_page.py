import os
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Lớp Page Object cơ sở cung cấp các thao tác tương tác an toàn với Explicit Wait."""

    DEFAULT_TIMEOUT = 10
    BASE_URL = os.getenv("BASE_URL", "https://the-internet.herokuapp.com").rstrip("/")

    def __init__(self, driver, timeout=DEFAULT_TIMEOUT):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, path=""):
        url = f"{self.BASE_URL}/{path.lstrip('/')}" if path else self.BASE_URL
        self.driver.get(url)
        return self

    def wait_for_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_for_all_present(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        element = self.wait_for_clickable(locator)
        element.click()
        return element

    def is_selected(self, locator):
        element = self.wait_for_visible(locator)
        return element.is_selected()