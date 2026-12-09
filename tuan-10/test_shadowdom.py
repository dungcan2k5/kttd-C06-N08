import os
import sys
import pytest
from selenium import webdriver
from selenium.common.exceptions import (
    DetachedShadowRootException,
    NoSuchShadowRootException,
    StaleElementReferenceException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time

BASE_URL = os.getenv("BASE_URL", "https://the-internet.herokuapp.com")
SHADOW_DOM_URL = f"{BASE_URL.rstrip('/')}/shadowdom"
DEFAULT_TIMEOUT = 10


@pytest.fixture(scope="module")
def driver():
    chrome_options = webdriver.ChromeOptions()

    # Chỉ bật headless và các cờ container trên Linux không có màn hình GUI
    if sys.platform.startswith("linux") and not os.getenv("DISPLAY"):
        chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")

    chrome_options.add_argument("--window-size=1920,1080")

    browser = webdriver.Chrome(options=chrome_options)
    yield browser
    browser.quit()


@pytest.fixture
def shadow_hosts(driver):
    driver.get(SHADOW_DOM_URL)
    wait = WebDriverWait(driver, DEFAULT_TIMEOUT)

    hosts = wait.until(
        lambda d: d.find_elements(By.CSS_SELECTOR, "my-paragraph")
        if len(d.find_elements(By.CSS_SELECTOR, "my-paragraph")) >= 2
        else False
    )
    assert len(hosts) == 2, f"Kỳ vọng 2 shadow host <my-paragraph>, thực tế: {len(hosts)}"
    return hosts


def wait_for_shadow_slots(driver, shadow_host, timeout=DEFAULT_TIMEOUT):
    """Chờ shadow_root sẵn sàng và trả về danh sách các thẻ <slot> bên trong."""
    def _find_slots(_):
        try:
            slots = shadow_host.shadow_root.find_elements(By.CSS_SELECTOR, "slot")
            return slots if slots else False
        except (
            DetachedShadowRootException,
            NoSuchShadowRootException,
            StaleElementReferenceException,
        ):
            return False

    return WebDriverWait(driver, timeout).until(_find_slots)


def get_projected_elements(driver, slot_element):
    """Lấy các element thực tế từ Light DOM được chiếu (projected) vào thẻ <slot>."""
    return driver.execute_script(
        "return arguments[0].assignedElements({flatten: true});",
        slot_element,
    )


def test_shadowdom_projected_slots_content(driver, shadow_hosts):
    """Xác minh số lượng và nội dung text của từng node được chiếu qua <slot>."""
    # --- Shadow Host 1: Slot chứa <span> ---
    first_slots = wait_for_shadow_slots(driver, shadow_hosts[0])
    assert len(first_slots) == 1
    assert first_slots[0].get_attribute("name") == "my-text"

    first_projected = get_projected_elements(driver, first_slots[0])
    assert len(first_projected) == 1
    assert first_projected[0].tag_name.lower() == "span"
    assert first_projected[0].text.strip() == "Let's have some different text!"

    # --- Shadow Host 2: Slot chứa danh sách <ul> ---
    second_slots = wait_for_shadow_slots(driver, shadow_hosts[1])
    assert len(second_slots) == 1
    assert second_slots[0].get_attribute("name") == "my-text"

    second_projected = get_projected_elements(driver, second_slots[0])
    assert len(second_projected) == 1
    assert second_projected[0].tag_name.lower() == "ul"


def test_shadowdom_nested_list_items(driver, shadow_hosts):
    """Kiểm tra chính xác số lượng và text từng <li> được chiếu qua <slot>."""
    slots = wait_for_shadow_slots(driver, shadow_hosts[1])
    projected_nodes = get_projected_elements(driver, slots[0])

    list_items = [
        li
        for node in projected_nodes
        for li in (
            [node]
            if node.tag_name.lower() == "li"
            else node.find_elements(By.CSS_SELECTOR, "li")
        )
    ]

    expected_texts = [
        "Let's have some different text!",
        "In a list!",
    ]

    assert len(list_items) == len(expected_texts), (
        f"Kỳ vọng {len(expected_texts)} phần tử <li>, thực tế: {len(list_items)}"
    )
    assert [item.text.strip() for item in list_items] == expected_texts