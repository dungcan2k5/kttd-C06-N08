"""
Bộ kiểm thử POM cho tính năng File Upload (/upload) - Tuần 11 (`tuan-11/test_upload.py`).
Phụ trách: Nguyễn Phúc Hưng (ismehwngg - Issue #81).
"""

import pytest


# @pytest.mark.skip(reason="TODO: ismehwngg - Issue #81 (Refactor T8 to UploadPage)")
"""
Bộ kiểm thử POM cho tính năng File Upload (/upload) - Tuần 11 (`tuan-11/test_upload.py`).
Phụ trách: Nguyễn Phúc Hưng (ismehwngg - Issue #81).
"""

from pages.upload_page import UploadPage


def test_upload_valid_file_pom(driver, tmp_path):
    """TC01 (Positive): Kiểm thử upload file hợp lệ dùng UploadPage."""
    test_file = tmp_path / "kiem_thu_tuan11.txt"
    test_file.write_text("Noi dung kiem thu POM - Nhom C06-N08", encoding="utf-8")

    upload_page = UploadPage(driver)
    upload_page.open_upload_page()
    upload_page.upload_file(test_file)

    assert "File Uploaded!" in upload_page.get_result_heading()
    assert upload_page.get_uploaded_filename() == test_file.name


def test_upload_file_invalid_pom(driver):
    """TC02 (Negative): Kiểm thử nhấn Upload khi không chọn file dùng UploadPage."""
    upload_page = UploadPage(driver)
    upload_page.open_upload_page()
    upload_page.submit_upload()

    error_text = upload_page.wait_for_empty_upload_error()
    assert "Internal Server Error" in error_text or "No file was chosen" in error_text
