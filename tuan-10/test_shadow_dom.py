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
from selenium.common.exceptions import InvalidSelectorException, NoSuchElementException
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


@pytest.mark.skip(reason="TODO: dungcan2k5 - Issue 1 (Shadow DOM smoke test)")
def test_shadow_dom_smoke_primary_text(driver):
    """
    Smoke Test 01 (dungcan2k5):
    - Định vị shadow host `my-paragraph` bằng By.CSS_SELECTOR và truy cập `.shadow_root`.
    - Kiểm tra văn bản hiển thị bên trong shadow root đầu tiên.
    """
    pass


@pytest.mark.skip(reason="TODO: dungcan2k5 - Issue 1 (Shadow DOM host & slot structure)")
def test_shadow_dom_host_and_slot_structure(driver):
    """
    Smoke Test 02 (dungcan2k5):
    - Kiểm tra tiêu đề trang `/shadowdom` và số lượng shadow host `my-paragraph`.
    - Xác nhận phần tử `<slot name='my-text'>` tồn tại bên trong shadow root chính.
    """
    pass


# =============================================================================
# ISSUE 2 - Ngô Quyết Thắng (nqthang05)
# Task: Automate multiple elements & slot assertions in Shadow DOM
# =============================================================================


@pytest.mark.skip(reason="TODO: nqthang05 - Issue 2 (Multiple elements & slot assertions)")
def test_shadow_dom_multiple_elements_and_slots(driver):
    """
    TC02 (nqthang05):
    - Dùng `find_elements` để lấy các phần tử danh sách (`<li>`) và `<slot>` trong Shadow DOM.
    - Kiểm tra chính xác số lượng phần tử và nội dung văn bản từng node được chiếu (projected slot).
    - Sử dụng `WebDriverWait` để đồng bộ hóa động (không dùng `time.sleep()`).
    """
    pass


# =============================================================================
# ISSUE 3 - Nguyễn Phúc Hưng (ismehwngg)
# Task: Implement Shadow DOM traversal via JavaScript execute_script
# =============================================================================


@pytest.mark.skip(reason="TODO: ismehwngg - Issue 3 (JS execute_script Shadow DOM traversal)")
def test_shadow_dom_js_execute_script_parity(driver):
    """
    TC03 (ismehwngg):
    - Truy cập `arguments[0].shadowRoot` thông qua `driver.execute_script()`.
    - So sánh chéo văn bản lấy qua JS với văn bản lấy qua Selenium `.shadow_root`.
    - Bọc toàn bộ thao tác tìm kiếm phần tử bằng `WebDriverWait`.
    """
    pass


# =============================================================================
# ISSUE 4 - Lê Thị Nga (Nga Thi Le)
# Task: Add negative & DOM isolation test cases for Shadow DOM
# =============================================================================


@pytest.mark.skip(reason="TODO: Nga Thi Le - Issue 4 (Outer DOM isolation negative test)")
def test_shadow_dom_outer_dom_isolation_negative(driver):
    """
    TC04-1 Negative (Nga Thi Le):
    - Cố tìm phần tử nằm bên trong shadow root trực tiếp qua `driver.find_element()`.
    - Xác nhận Selenium ném ra `NoSuchElementException` đúng với cơ chế đóng gói DOM.
    """
    pass


@pytest.mark.skip(reason="TODO: Nga Thi Le - Issue 4 (Invalid CSS selector in shadow_root)")
def test_shadow_dom_invalid_selector_negative(driver):
    """
    TC04-2 Negative (Nga Thi Le):
    - Kiểm tra selector CSS không hợp lệ hoặc không tồn tại bên trong `shadow_root`
      được xử lý thất bại rõ ràng (`InvalidSelectorException` / `NoSuchElementException`).
    """
    pass


if __name__ == "__main__":
    pytest.main(["-v", "-s", __file__])
