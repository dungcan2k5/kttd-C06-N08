import os
import pytest
# import time  # Bỏ comment dòng này khi cần dùng time.sleep() để demo trực quan
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    chrome_options = webdriver.ChromeOptions()

    # Tự động bật Headless Mode trên Linux/Codespaces/CI
    # khi môi trường không có màn hình GUI (không có DISPLAY).
    if os.name != "nt" and not os.getenv("DISPLAY"):
        chrome_options.add_argument("--headless=new")

    # Các tùy chọn hỗ trợ Chrome chạy ổn định trong môi trường CI/Linux.
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    # Thiết lập kích thước cửa sổ trình duyệt.
    chrome_options.add_argument("--window-size=1920,1080")

    # Bật Performance Log để theo dõi HTTP response.
    chrome_options.set_capability(
        "goog:loggingPrefs",
        {"performance": "ALL"}
    )

    browser = webdriver.Chrome(options=chrome_options)

    yield browser

    # input("\nNhấn Enter để đóng trình duyệt...")  # Bỏ comment nếu muốn giữ trình duyệt khi demo
    # Đóng trình duyệt sau khi mỗi test kết thúc.
    browser.quit()


def test_dropdown_default_state(driver):
    """Testcase 1: Kiểm tra trạng thái mặc định của Dropdown"""
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/dropdown")

    dropdown_element = wait.until(EC.presence_of_element_located((By.ID, "dropdown")))
    select_obj = Select(dropdown_element)
    # time.sleep(1.5)  # Bỏ comment để quan sát trạng thái mặc định của Dropdown

    assert len(select_obj.options) == 3, "Lỗi: Dropdown phải có đúng 3 lựa chọn"
    default_option = select_obj.first_selected_option

    assert default_option.text == "Please select an option", "Lỗi: Văn bản mặc định không khớp"
    assert default_option.is_enabled() is False, "Lỗi: Option mặc định phải ở trạng thái vô hiệu hóa"

    print("\n[PASS] Testcase 1: Kiểm tra trạng thái mặc định của Dropdown thành công!")


def test_dropdown_selection_methods(driver):
    """Testcase 2: Kiểm tra thao tác chọn các giá trị trong Dropdown"""
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/dropdown")

    dropdown_element = wait.until(EC.element_to_be_clickable((By.ID, "dropdown")))
    select_obj = Select(dropdown_element)

    # Chọn Option 1 bằng value
    select_obj.select_by_value("1")
    assert select_obj.first_selected_option.text == "Option 1", "Lỗi: Chọn theo value='1' thất bại"
    # time.sleep(1.5)  # Bỏ comment để quan sát kết quả chọn Option 1

    # Chọn Option 2 bằng visible_text
    select_obj.select_by_visible_text("Option 2")
    assert select_obj.first_selected_option.text == "Option 2", "Lỗi: Chọn theo visible_text thất bại"
    # time.sleep(1.5)  # Bỏ comment để quan sát kết quả chọn Option 2

    # Chọn lại Option 1 bằng index
    select_obj.select_by_index(1)
    assert select_obj.first_selected_option.text == "Option 1", "Lỗi: Chọn theo index=1 thất bại"
    # time.sleep(1.5)  # Bỏ comment để quan sát kết quả chọn lại Option 1

    print("\n[PASS] Testcase 2: Kiểm tra thao tác chọn các giá trị trong Dropdown thành công!")


def test_checkboxes_toggle(driver):
    """Testcase 3 (Happy Path): Kiểm tra trạng thái và thao tác bật/tắt Checkboxes"""
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/checkboxes")

    wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "form#checkboxes input")))
    checkboxes = driver.find_elements(By.CSS_SELECTOR, "form#checkboxes input")
    assert len(checkboxes) == 2, "Lỗi: Trang phải có đúng 2 phần tử checkbox"

    cb1, cb2 = checkboxes[0], checkboxes[1]

    assert cb1.get_attribute("type") == "checkbox", "Lỗi: Phần tử 1 không phải checkbox"
    assert cb2.get_attribute("type") == "checkbox", "Lỗi: Phần tử 2 không phải checkbox"
    assert cb1.is_enabled() is True and cb2.is_enabled() is True, "Lỗi: Checkbox phải cho phép tương tác"

    # Kiểm tra trạng thái mặc định
    assert cb1.is_selected() is False, "Lỗi: Checkbox 1 mặc định phải chưa được tick"
    assert cb2.is_selected() is True, "Lỗi: Checkbox 2 mặc định phải đã được tick"
    # time.sleep(1.5)  # Bỏ comment để quan sát trạng thái ban đầu của 2 checkbox

    # Click tick Checkbox 1
    cb1.click()
    assert cb1.is_selected() is True, "Lỗi: Checkbox 1 chưa chuyển sang trạng thái đã tick"
    # time.sleep(1.5)  # Bỏ comment để quan sát Checkbox 1 sau khi tick

    # Click bỏ tick Checkbox 2
    cb2.click()
    assert cb2.is_selected() is False, "Lỗi: Checkbox 2 chưa chuyển sang trạng thái bỏ tick"
    # time.sleep(1.5)  # Bỏ comment để quan sát Checkbox 2 sau khi bỏ tick

    print("\n[PASS] Testcase 3: Kiểm tra trạng thái và thao tác click Checkboxes thành công!")


def test_checkboxes_not_persisted_after_refresh(driver):
    """
    TC03 – Trạng thái checkbox không được lưu sau khi tải lại trang (Negative / Fail Case)
    Mục tiêu: Kiểm tra trạng thái checkbox đã thay đổi bởi người dùng sẽ bị mất sau khi tải lại trang,
    xác nhận trang không có cơ chế lưu trạng thái bền vững (no persistence).
    """
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/checkboxes")

    # Bước 1: Lấy danh sách checkbox và kiểm tra trạng thái mặc định ban đầu
    wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "form#checkboxes input")))
    checkboxes = driver.find_elements(By.CSS_SELECTOR, "form#checkboxes input")
    cb1, cb2 = checkboxes[0], checkboxes[1]

    assert cb1.is_selected() is False, "Lỗi: Checkbox 1 mặc định phải chưa chọn"
    assert cb2.is_selected() is True, "Lỗi: Checkbox 2 mặc định phải đã chọn"
    # time.sleep(1.5)  # Bỏ comment để quan sát trạng thái ban đầu trước khi thao tác

    # Bước 2: Người dùng thay đổi trạng thái cả 2 checkbox (cb1 -> True, cb2 -> False)
    cb1.click()
    cb2.click()
    assert cb1.is_selected() is True, "Lỗi: Checkbox 1 chưa được tick sau khi click"
    assert cb2.is_selected() is False, "Lỗi: Checkbox 2 chưa bị bỏ tick sau khi click"
    # time.sleep(1.5)  # Bỏ comment để quan sát trạng thái đã thay đổi trước khi tải lại trang

    # Bước 3: Tải lại trang (Reload / Refresh)
    driver.refresh()

    # Bước 4: Tìm lại phần tử sau khi DOM tải lại (tránh lỗi StaleElementReferenceException)
    wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "form#checkboxes input")))
    checkboxes_after_refresh = driver.find_elements(By.CSS_SELECTOR, "form#checkboxes input")
    cb1_after, cb2_after = checkboxes_after_refresh[0], checkboxes_after_refresh[1]
    # time.sleep(1.5)  # Bỏ comment để quan sát trạng thái sau khi tải lại trang

    # Bước 5: Xác nhận trạng thái vừa thay đổi đã bị mất, quay về mặc định ban đầu
    assert cb1_after.is_selected() is False, "Lỗi: Checkbox 1 vẫn giữ trạng thái đã chọn sau khi refresh"
    assert cb2_after.is_selected() is True, "Lỗi: Checkbox 2 không quay về trạng thái mặc định sau khi refresh"

    # Ghi chú: Nếu cần testcase báo FAILED đỏ trên terminal khi trạng thái bị mất sau refresh,
    # hãy comment 2 dòng assert trên và dùng 2 dòng dưới đây:
    # assert cb1_after.is_selected() is True, "FAIL CASE: Trạng thái Checkbox 1 bị mất sau khi tải lại trang!"
    # assert cb2_after.is_selected() is False, "FAIL CASE: Trạng thái Checkbox 2 bị mất sau khi tải lại trang!"

    print("\n[PASS] TC03: Xác nhận trạng thái checkbox không được lưu sau khi tải lại trang thành công!")


if __name__ == "__main__":
    pytest.main(["-v", "-s", __file__])