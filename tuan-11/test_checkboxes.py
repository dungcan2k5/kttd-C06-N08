import pytest
from pages.checkboxes_page import CheckboxesPage


@pytest.mark.xfail(
    reason="Test case cố tình thao tác sai từ Tuần 7 (click 2 lần làm checkbox trở về trạng thái chưa chọn)",
    strict=True,
)
def test_checkboxes_fail_case_invalid_action(driver):
    """
    Test case (Expected Fail): Kiểm tra thao tác sai (click đúp vào Checkbox 1).
    Sử dụng Page Object và Explicit Wait, không dùng time.sleep().
    """
    checkboxes_page = CheckboxesPage(driver).open_page()

    # Thao tác sai: click 2 lần khiến checkbox được chọn rồi bị bỏ chọn
    checkboxes_page.double_click_checkbox_1()

    # Giữ nguyên assertion kỳ vọng sai từ T7 (pytest sẽ ghi nhận XFAIL và pass CI)
    assert checkboxes_page.is_checkbox_1_selected(), (
        "LỖI CỐ TÌNH: Thao tác sai (click 2 lần) khiến Checkbox 1 không giữ được trạng thái chọn!"
    )


def test_checkbox_happy_path(driver):
    """Test case (Happy Path): Kiểm tra trạng thái mặc định và đảo trạng thái cả 2 checkbox."""
    checkboxes_page = CheckboxesPage(driver).open_page()

    assert checkboxes_page.get_checkbox_count() == 2, "Lỗi: Trang phải hiển thị đúng 2 checkbox"

    # Kiểm tra trạng thái mặc định trước khi thao tác
    assert not checkboxes_page.is_checkbox_1_selected(), (
        "Lỗi: Checkbox 1 mặc định phải ở trạng thái chưa chọn"
    )
    assert checkboxes_page.is_checkbox_2_selected(), (
        "Lỗi: Checkbox 2 mặc định phải ở trạng thái đã chọn"
    )

    # Thực hiện thao tác click để đảo ngược trạng thái
    checkboxes_page.toggle_both_checkboxes()

    # Kiểm tra trạng thái sau khi click
    assert checkboxes_page.is_checkbox_1_selected(), (
        "Lỗi: Checkbox 1 thao tác click không thành công"
    )
    assert not checkboxes_page.is_checkbox_2_selected(), (
        "Lỗi: Checkbox 2 thao tác bỏ click không thành công"
    )