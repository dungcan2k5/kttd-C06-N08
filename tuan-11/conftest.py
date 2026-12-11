"""
Cấu hình pytest fixtures dùng chung cho bộ kiểm thử POM Tuần 11 (`tuan-11/`).

Phụ trách khởi tạo & chuẩn hóa: Phùng Dũng (dungcan2k5 - Issue #79).
Lưu ý: Toàn bộ mã nguồn POM Tuần 11 nằm gọn trong thư mục `tuan-11/`
(không đặt `pages/`, `conftest.py`, `locators.py` ra thư mục cha).
"""

import os
import sys
import pytest
from selenium import webdriver

# Thêm thư mục `tuan-11/` vào sys.path để import `pages.*` và `locators` hoạt động
# dù chạy `pytest tuan-11/` từ thư mục gốc hay chạy trực tiếp bên trong `tuan-11/`.
_WEEK11_DIR = os.path.dirname(os.path.abspath(__file__))
if _WEEK11_DIR not in sys.path:
    sys.path.insert(0, _WEEK11_DIR)

BASE_URL = "https://the-internet.herokuapp.com"


# =============================================================================
# ISSUE 1 (#79) - Phùng Dũng (dungcan2k5)
# Task: Standardize browser/driver pytest fixtures in tuan-11/conftest.py
# =============================================================================


def pytest_addoption(parser):
    """Thêm tùy chọn dòng lệnh `--headless` để bật nhanh chế độ chạy nền."""
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Chạy Chrome ở chế độ headless (không mở cửa sổ GUI).",
    )


@pytest.fixture(scope="session")
def base_url():
    """Trả về URL gốc của ứng dụng kiểm thử the-internet."""
    return BASE_URL


@pytest.fixture
def driver(request):
    """
    Fixture WebDriver chuẩn hóa dùng chung cho toàn bộ bộ kiểm thử POM trong `tuan-11/`:
    - Tự bật chế độ headless khi truyền `--headless`, đặt `HEADLESS=1`,
      hoặc chạy trong môi trường Linux/CI không có màn hình GUI (DISPLAY).
    - Không trộn `implicitly_wait()`; toàn bộ thao tác chờ đi qua `WebDriverWait` trong `BasePage`.
    - Bật Chrome Performance Log để tái sử dụng cho cả bộ kiểm thử Auth (Tuần 9).
    - Đảm bảo `browser.quit()` luôn chạy ở bước teardown để tránh rò rỉ tiến trình.
    """
    chrome_options = webdriver.ChromeOptions()

    run_headless = (
        request.config.getoption("--headless")
        or os.getenv("HEADLESS") == "1"
        or (os.name != "nt" and not os.getenv("DISPLAY"))
    )
    if run_headless:
        chrome_options.add_argument("--headless=new")

    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")

    # Bật Performance Log phục vụ kiểm tra mã HTTP status (Basic/Digest Auth)
    chrome_options.set_capability(
        "goog:loggingPrefs",
        {"performance": "ALL"},
    )

    browser = webdriver.Chrome(options=chrome_options)
    yield browser
    browser.quit()


# =============================================================================
# Week 6 & Week 7 POM Migration - Thắng (ngthang05)
# Task: Provide CheckboxesPage fixture for /checkboxes POM suite
# =============================================================================


@pytest.fixture
def checkboxes_page(driver):
    """Khởi tạo Page Object CheckboxesPage dùng chung cho các test case Tuần 7."""
    from pages.checkboxes_page import CheckboxesPage

    return CheckboxesPage(driver)