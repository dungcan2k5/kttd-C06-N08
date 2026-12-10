"""
Bộ kiểm thử tự động Tuần 10 (W2) - Tính năng Shadow DOM (/shadowdom).
Trang đích: https://the-internet.herokuapp.com/shadowdom

Quy ước tránh xung đột khi merge vào nhánh `week-10`:
- Mỗi thành viên tạo nhánh riêng từ `week-10` (ví dụ: t10-pdung, t10-thang, t10-hung, t10-nga, t10-tiendung).
- Chỉ chỉnh sửa trong đúng phần hàm được phân công bên dưới.
- Tuyệt đối không sử dụng `time.sleep()`; sử dụng `WebDriverWait` + `expected_conditions`.
"""

import os
import pytest
from selenium import webdriver
from selenium.common.exceptions import (
    DetachedShadowRootException,
    InvalidSelectorException,
    NoSuchElementException,
    NoSuchShadowRootException,
    StaleElementReferenceException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SHADOW_DOM_URL = "https://the-internet.herokuapp.com/shadowdom"
DEFAULT_TIMEOUT = 10


@pytest.fixture
def driver():
    """
    Fixture dùng chung cho bộ kiểm thử Shadow DOM.
    - Tự động bật chế độ headless trên môi trường Linux/CI không có màn hình GUI
      hoặc khi biến môi trường HEADLESS=1 được thiết lập.
    - Luôn gọi driver.quit() ở bước teardown để tránh rò rỉ tiến trình Chrome.
    """
    chrome_options = webdriver.ChromeOptions()
    if (os.name != "nt" and not os.getenv("DISPLAY")) or os.getenv("HEADLESS") == "1":
        chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")

    browser = webdriver.Chrome(options=chrome_options)
    yield browser
    browser.quit()


# =============================================================================
# ISSUE 1 - Phùng Dũng (dungcan2k5)
# Task: Setup Shadow DOM test structure & baseline smoke test using .shadow_root
# =============================================================================


def test_shadow_dom_smoke_primary_text(driver):
    """
    Smoke Test 01 (dungcan2k5):
    - Định vị shadow host `my-paragraph` bằng By.CSS_SELECTOR và truy cập `.shadow_root`.
    - Kiểm tra văn bản hiển thị bên trong shadow root đầu tiên khớp kỳ vọng.
    """
    wait = WebDriverWait(driver, DEFAULT_TIMEOUT)

    # 1. Điều hướng tới trang Shadow DOM
    driver.get(SHADOW_DOM_URL)

    # 2. Chờ shadow host đầu tiên xuất hiện trên DOM bằng Explicit Wait
    shadow_host = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "my-paragraph"))
    )

    # 3. Truy cập ShadowRoot bằng API chuẩn Selenium 4 (.shadow_root)
    shadow_root = shadow_host.shadow_root
    assert shadow_root is not None, "Không thể truy cập .shadow_root của phần tử my-paragraph"

    # 4. Chờ phần tử <p> bên trong shadow root hiển thị nội dung văn bản
    paragraph = wait.until(
        lambda _: shadow_root.find_element(By.CSS_SELECTOR, "p")
    )
    actual_text = paragraph.text.strip()

    # 5. Kiểm tra nội dung văn bản bên trong shadow root chính
    expected_text = "Let's have some different text!"
    assert actual_text == expected_text, (
        f"Văn bản bên trong shadow root chính không khớp: "
        f"nhận được '{actual_text}', kỳ vọng '{expected_text}'"
    )


def test_shadow_dom_host_and_slot_structure(driver):
    """
    Smoke Test 02 (dungcan2k5):
    - Kiểm tra tiêu đề trang `/shadowdom` và số lượng shadow host `my-paragraph`.
    - Xác nhận phần tử `<slot name='my-text'>` tồn tại bên trong shadow root chính.
    """
    wait = WebDriverWait(driver, DEFAULT_TIMEOUT)

    # 1. Mở trang /shadowdom và chờ tiêu đề trang hiển thị
    driver.get(SHADOW_DOM_URL)
    heading = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "h1")))
    assert heading.text.strip() == "Simple template", (
        f"Tiêu đề trang không đúng: '{heading.text.strip()}'"
    )

    # 2. Chờ toàn bộ các shadow host my-paragraph xuất hiện trên trang
    shadow_hosts = wait.until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "my-paragraph"))
    )
    assert len(shadow_hosts) == 2, (
        f"Kỳ vọng có 2 shadow host 'my-paragraph', thực tế tìm thấy {len(shadow_hosts)}"
    )

    # 3. Kiểm tra thẻ <slot name='my-text'> bên trong shadow root đầu tiên
    primary_shadow_root = shadow_hosts[0].shadow_root
    slot_element = wait.until(
        lambda _: primary_shadow_root.find_element(By.CSS_SELECTOR, "slot[name='my-text']")
    )
    assert slot_element.get_attribute("name") == "my-text", (
        "Thuộc tính name của thẻ <slot> trong shadow root không phải 'my-text'"
    )
    assert slot_element.text.strip() == "My default text", (
        f"Văn bản mặc định (fallback) của slot không đúng: '{slot_element.text.strip()}'"
    )


# =============================================================================
# ISSUE 2 - Ngô Quyết Thắng (nqthang05)
# Task: Automate multiple elements & slot assertions in Shadow DOM
# =============================================================================


def _wait_for_shadow_hosts(driver, expected_count=2, timeout=DEFAULT_TIMEOUT):
    """Chờ đủ số lượng shadow host <my-paragraph> xuất hiện trên trang."""
    driver.get(SHADOW_DOM_URL)
    wait = WebDriverWait(driver, timeout)
    hosts = wait.until(
        lambda d: d.find_elements(By.CSS_SELECTOR, "my-paragraph")
        if len(d.find_elements(By.CSS_SELECTOR, "my-paragraph")) >= expected_count
        else False
    )
    assert len(hosts) == expected_count, (
        f"Kỳ vọng {expected_count} shadow host <my-paragraph>, thực tế: {len(hosts)}"
    )
    return hosts


def _wait_for_shadow_slots(driver, shadow_host, timeout=DEFAULT_TIMEOUT):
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


def _get_projected_elements(driver, slot_element):
    """Lấy các element thực tế từ Light DOM được chiếu (projected) vào thẻ <slot>."""
    return driver.execute_script(
        "return arguments[0].assignedElements({flatten: true});",
        slot_element,
    )


def test_shadow_dom_multiple_elements_and_slots(driver):
    """
    TC02-1 (nqthang05):
    - Dùng `find_elements` để lấy các thẻ `<slot>` trong Shadow DOM.
    - Xác minh số lượng, thuộc tính `name` và nội dung từng node được chiếu qua `<slot>`.
    """
    shadow_hosts = _wait_for_shadow_hosts(driver)

    # --- Shadow Host 1: Slot chứa <span> ---
    first_slots = _wait_for_shadow_slots(driver, shadow_hosts[0])
    assert len(first_slots) == 1
    assert first_slots[0].get_attribute("name") == "my-text"

    first_projected = _get_projected_elements(driver, first_slots[0])
    assert len(first_projected) == 1
    assert first_projected[0].tag_name.lower() == "span"
    assert first_projected[0].text.strip() == "Let's have some different text!"

    # --- Shadow Host 2: Slot chứa danh sách <ul> ---
    second_slots = _wait_for_shadow_slots(driver, shadow_hosts[1])
    assert len(second_slots) == 1
    assert second_slots[0].get_attribute("name") == "my-text"

    second_projected = _get_projected_elements(driver, second_slots[0])
    assert len(second_projected) == 1
    assert second_projected[0].tag_name.lower() == "ul"


def test_shadow_dom_nested_list_items(driver):
    """
    TC02-2 (nqthang05):
    - Dùng `find_elements` để truy xuất các phần tử danh sách (`<li>`) được chiếu qua `<slot>`.
    - Kiểm tra chính xác số lượng phần tử và nội dung văn bản từng `<li>`.
    """
    shadow_hosts = _wait_for_shadow_hosts(driver)
    slots = _wait_for_shadow_slots(driver, shadow_hosts[1])
    projected_nodes = _get_projected_elements(driver, slots[0])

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


# =============================================================================
# ISSUE 3 - Nguyễn Phúc Hưng (ismehwngg)
# Task: Implement Shadow DOM traversal via JavaScript execute_script
# =============================================================================


# @pytest.mark.skip(reason="TODO: ismehwngg - Issue 3 (JS execute_script Shadow DOM traversal)")
def test_shadow_dom_js_execute_script_parity(driver):
    """
    TC03 (ismehwngg):
    - Truy cập `arguments[0].shadowRoot` thông qua `driver.execute_script()`.
    - So sánh chéo văn bản lấy qua JS với văn bản lấy qua Selenium `.shadow_root`.
    - Bọc toàn bộ thao tác tìm kiếm phần tử bằng `WebDriverWait`.
    """
    wait = WebDriverWait(driver, DEFAULT_TIMEOUT)

    # 1. Mở trang /shadowdom và chờ toàn bộ shadow host `my-paragraph` xuất hiện
    driver.get(SHADOW_DOM_URL)
    shadow_hosts = wait.until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "my-paragraph"))
    )
    assert len(shadow_hosts) == 2, (
        f"Kỳ vọng tìm thấy 2 shadow host 'my-paragraph', thực tế: {len(shadow_hosts)}"
    )

    # 2. Duyệt từng shadow host để đối chiếu kết quả giữa JS execute_script và Selenium .shadow_root
    for index, host in enumerate(shadow_hosts, start=1):
        # Truy cập thẻ <p> bên trong shadowRoot bằng JavaScript execute_script
        js_paragraph = wait.until(
            lambda d, h=host: d.execute_script(
                "return arguments[0].shadowRoot && arguments[0].shadowRoot.querySelector('p');",
                h,
            )
        )
        # Truy cập thẻ <p> bên trong shadowRoot bằng API chuẩn Selenium 4 (.shadow_root)
        native_paragraph = wait.until(
            lambda _, h=host: h.shadow_root.find_element(By.CSS_SELECTOR, "p")
        )

        # Kiểm tra độ khớp văn bản hiển thị (projected text) của thẻ <p>
        assert js_paragraph.text.strip() == native_paragraph.text.strip(), (
            f"Lệch văn bản <p> tại host #{index}: "
            f"JS='{js_paragraph.text.strip()}' vs Native='{native_paragraph.text.strip()}'"
        )

        # Truy cập thẻ <slot name='my-text'> bằng JS execute_script và Selenium .shadow_root
        js_slot = wait.until(
            lambda d, h=host: d.execute_script(
                "return arguments[0].shadowRoot && arguments[0].shadowRoot.querySelector(\"slot[name='my-text']\");",
                h,
            )
        )
        native_slot = wait.until(
            lambda _, h=host: h.shadow_root.find_element(By.CSS_SELECTOR, "slot[name='my-text']")
        )

        # Kiểm tra độ khớp văn bản fallback mặc định của thẻ <slot>
        assert js_slot.text.strip() == native_slot.text.strip(), (
            f"Lệch văn bản <slot> tại host #{index}: "
            f"JS='{js_slot.text.strip()}' vs Native='{native_slot.text.strip()}'"
        )


# =============================================================================
# ISSUE 4 - Lê Thị Nga (Nga Thi Le)
# Task: Add negative & DOM isolation test cases for Shadow DOM
# =============================================================================


def test_shadow_dom_outer_dom_isolation_negative(driver):
    """
    TC04-1 Negative (Nga Thi Le):
    - Cố tìm phần tử nằm bên trong shadow root trực tiếp qua `driver.find_element()`.
    - Xác nhận Selenium ném ra `NoSuchElementException` đúng với cơ chế đóng gói DOM.
    """
    driver.get(SHADOW_DOM_URL)
    WebDriverWait(driver, DEFAULT_TIMEOUT).until(
        EC.presence_of_element_located((By.TAG_NAME, "my-paragraph"))
    )
    with pytest.raises(NoSuchElementException):
        driver.find_element(By.CSS_SELECTOR, "my-paragraph p")


def test_shadow_dom_invalid_selector_negative(driver):
    """
    TC04-2 Negative (Nga Thi Le):
    - Kiểm tra selector CSS không hợp lệ hoặc không tồn tại bên trong `shadow_root`
      được xử lý thất bại rõ ràng (`InvalidSelectorException` / `NoSuchElementException`).
    """
    driver.get(SHADOW_DOM_URL)
    shadow_host = WebDriverWait(driver, DEFAULT_TIMEOUT).until(
        EC.presence_of_element_located((By.TAG_NAME, "my-paragraph"))
    )
    shadow_root = shadow_host.shadow_root

    with pytest.raises(NoSuchElementException):
        shadow_root.find_element(By.CSS_SELECTOR, ".non-existent-shadow-element")

    with pytest.raises(InvalidSelectorException):
        shadow_root.find_element(By.CSS_SELECTOR, "div[invalid==syntax")


if __name__ == "__main__":
    pytest.main(["-v", "-s", __file__])