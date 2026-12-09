"""
Bộ kiểm thử POM cho tính năng Basic/Digest Auth - Tuần 11 (`tuan-11/test_auth.py`).
Phụ trách: Nguyễn Phúc Hưng (ismehwngg - Issue #81).
"""

import pytest
from pages.auth_page import AuthPage

# @pytest.mark.skip(reason="TODO: ismehwngg - Issue #81 (Refactor T9 to AuthPage)")
"""
Bộ kiểm thử POM cho tính năng Basic/Digest Auth - Tuần 11 (`tuan-11/test_auth.py`).
Phụ trách: Nguyễn Phúc Hưng (ismehwngg - Issue #81).
"""

@pytest.mark.parametrize("endpoint", ["basic_auth", "digest_auth"])
def test_auth_valid_pom(driver, endpoint):
    """TC01 (Positive): Kiểm thử Basic/Digest Auth hợp lệ (admin/admin) dùng AuthPage."""
    auth_page = AuthPage(driver)
    auth_page.open_with_credentials(endpoint, "admin", "admin")

    expected_heading = "Basic Auth" if endpoint == "basic_auth" else "Digest Auth"
    assert auth_page.get_heading_text() == expected_heading
    assert "Congratulations! You must have the proper credentials." in auth_page.get_success_message()


@pytest.mark.parametrize("endpoint", ["basic_auth", "digest_auth"])
def test_auth_invalid_pom(driver, endpoint):
    """TC02 (Negative): Kiểm thử Basic/Digest Auth sai thông tin trả về HTTP 401."""
    auth_page = AuthPage(driver)
    auth_page.open_with_credentials(endpoint, "wrong_user", "wrong_pass")

    statuses = auth_page.get_http_statuses(endpoint)
    assert 401 in statuses, f"Kỳ vọng nhận mã HTTP 401 cho /{endpoint}, thực tế: {statuses}"

