"""
Cấu hình pytest fixtures dùng chung cho bộ kiểm thử POM Tuần 11 (`tuan-11/`).

Phụ trách khởi tạo & chuẩn hóa: Phùng Dũng (dungcan2k5 - Issue #79).
Lưu ý: Toàn bộ mã nguồn POM Tuần 11 nằm gọn trong thư mục `tuan-11/`
(không đặt `pages/`, `conftest.py`, `locators.py` ra thư mục cha).
"""

import os
import sys
import pytest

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


@pytest.fixture(scope="session")
def base_url():
    """TODO: dungcan2k5 - Trả về URL gốc của trang kiểm thử."""
    pass


@pytest.fixture
def driver():
    """TODO: dungcan2k5 - Khởi tạo và giải phóng Chrome WebDriver chuẩn hóa."""
    pass
