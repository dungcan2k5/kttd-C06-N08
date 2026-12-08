"""
Bộ kiểm thử POM cho tính năng Basic/Digest Auth - Tuần 11 (`tuan-11/test_auth.py`).
Phụ trách: Nguyễn Phúc Hưng (ismehwngg - Issue #81).
"""

import pytest


@pytest.mark.skip(reason="TODO: ismehwngg - Issue #81 (Refactor T9 to AuthPage)")
@pytest.mark.parametrize("endpoint", ["basic_auth", "digest_auth"])
def test_auth_valid_pom(driver, endpoint):
    """TODO: ismehwngg - Refactor kiểm thử Auth hợp lệ dùng AuthPage."""
    pass


@pytest.mark.skip(reason="TODO: ismehwngg - Issue #81 (Refactor T9 to AuthPage)")
@pytest.mark.parametrize("endpoint", ["basic_auth", "digest_auth"])
def test_auth_invalid_pom(driver, endpoint):
    """TODO: ismehwngg - Refactor kiểm thử Auth sai thông tin dùng AuthPage."""
    pass
