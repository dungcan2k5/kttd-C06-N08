import os
import sys
import pytest
from selenium import webdriver

# Đảm bảo import được `pages` và `locators` dù chạy pytest từ root hay từ tuan-11/
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)


@pytest.fixture
def driver():
    chrome_options = webdriver.ChromeOptions()

    if sys.platform.startswith("linux") and not os.getenv("DISPLAY"):
        chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")

    browser = webdriver.Chrome(options=chrome_options)
    if os.name == "nt" or os.getenv("DISPLAY"):
        browser.maximize_window()

    yield browser
    browser.quit()