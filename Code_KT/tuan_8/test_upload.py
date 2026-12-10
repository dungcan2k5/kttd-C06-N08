import os
import pytest
# import time  # Bỏ comment dòng này khi cần dùng time.sleep() để demo trực quan
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

UPLOAD_URL = "https://the-internet.herokuapp.com/upload"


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

    # Tắt log thừa của DevTools trên console Windows.
    chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])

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


def test_upload_valid_file(driver, tmp_path):
    """
    TC01 (Pass Case): Tải lên tệp hợp lệ (.txt) thành công.
    Kết quả kỳ vọng khi chạy pytest: PASSED.
    """
    # Chuẩn bị tệp tạm thời và lấy đường dẫn tuyệt đối bằng os.path.abspath
    test_file = tmp_path / "kiem_thu_nhom08.txt"
    test_file.write_text("Noi dung kiem thu tu dong - Nhom C06-N08", encoding="utf-8")
    file_path = os.path.abspath(str(test_file))
    assert os.path.exists(file_path), f"Lỗi: Không tìm thấy tệp nguồn tại {file_path}"

    wait = WebDriverWait(driver, 10)
    driver.get(UPLOAD_URL)

    # Bước 1: Chờ thẻ input file xuất hiện và truyền đường dẫn tệp qua send_keys
    file_input = wait.until(EC.presence_of_element_located((By.ID, "file-upload")))
    file_input.send_keys(file_path)
    # time.sleep(1.5)  # Bỏ comment để quan sát tên tệp đã được chọn vào ô input

    # Bước 2: Bấm nút Upload
    upload_button = wait.until(EC.element_to_be_clickable((By.ID, "file-submit")))
    upload_button.click()

    # Bước 3: Chờ trang kết quả hiển thị và xác nhận tiêu đề + tên tệp khớp kỳ vọng
    success_heading = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "h3")))
    assert "File Uploaded!" in success_heading.text, (
        f"Lỗi: Tiêu đề trang không đúng ('{success_heading.text}'), kỳ vọng 'File Uploaded!'"
    )

    uploaded_filename_el = wait.until(EC.visibility_of_element_located((By.ID, "uploaded-files")))
    actual_filename = uploaded_filename_el.text.strip()
    assert actual_filename == test_file.name, (
        f"Lỗi: Tên tệp hiển thị ('{actual_filename}') không khớp với '{test_file.name}'"
    )
    # time.sleep(1.5)  # Bỏ comment để quan sát màn hình tải lên thành công

    print(f"\n[PASS] TC01: Tải lên tệp hợp lệ '{actual_filename}' thành công!")


def test_upload_empty_file_fail_case(driver):
    """
    TC02 (Fail Case): Bấm Upload khi chưa chọn tệp nào.
    Kỳ vọng hệ thống phải chặn và hiển thị thông báo 'No file was chosen',
    nhưng thực tế server trả về 'Internal Server Error' -> Pytest báo FAILED.
    """
    wait = WebDriverWait(driver, 10)
    driver.get(UPLOAD_URL)

    # Bước 1: Không chọn tệp, bấm trực tiếp nút Upload
    upload_button = wait.until(EC.element_to_be_clickable((By.ID, "file-submit")))
    # time.sleep(1.5)  # Bỏ comment để quan sát trạng thái chưa chọn tệp
    upload_button.click()

    # Bước 2: Chờ trang phản hồi sau khi submit form rỗng
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
    # time.sleep(1.5)  # Bỏ comment để quan sát lỗi 'Internal Server Error' trên trình duyệt

    # Bước 3: Xác nhận thông báo kiểm tra hợp lệ (sẽ FAILED do server sập lỗi 500)
    assert "No file was chosen" in driver.page_source, (
        "FAIL CASE: Hệ thống không kiểm tra tệp rỗng trước khi gửi, server trả về 'Internal Server Error'!"
    )


def test_upload_invalid_file_fail_case(driver, tmp_path):
    """
    TC03 (Fail Case): Cố tình tải lên tệp định dạng thực thi (.exe).
    Kỳ vọng hệ thống phải từ chối và báo 'Unsupported file format',
    nhưng thực tế trang mẫu vẫn cho tải lên ('File Uploaded!') -> Pytest báo FAILED.
    """
    # Tạo tệp giả định dạng .exe trong thư mục tạm tmp_path (tự dọn dẹp sau khi chạy)
    invalid_file = tmp_path / "virus_gia.exe"
    invalid_file.write_text("Day la file exe dung de test invalid input.", encoding="utf-8")
    file_path = os.path.abspath(str(invalid_file))
    assert os.path.exists(file_path), f"Lỗi: Không tìm thấy tệp thử nghiệm tại {file_path}"

    wait = WebDriverWait(driver, 10)
    driver.get(UPLOAD_URL)

    # Bước 1: Truyền đường dẫn tệp .exe vào ô input
    file_input = wait.until(EC.presence_of_element_located((By.ID, "file-upload")))
    file_input.send_keys(file_path)
    # time.sleep(1.5)  # Bỏ comment để quan sát tệp .exe đã được chọn

    # Bước 2: Bấm nút Upload
    upload_button = wait.until(EC.element_to_be_clickable((By.ID, "file-submit")))
    upload_button.click()

    # Bước 3: Chờ thông báo phản hồi từ trang
    result_message = wait.until(EC.visibility_of_element_located((By.TAG_NAME, "h3")))
    # time.sleep(1.5)  # Bỏ comment để quan sát kết quả trên trình duyệt

    # Bước 4: Kỳ vọng web chặn file .exe (sẽ FAILED do web hiện 'File Uploaded!')
    assert result_message.text == "Unsupported file format", (
        f"FAIL CASE: Tải lên tệp .exe nhưng hệ thống không chặn, lại báo '{result_message.text}'!"
    )


if __name__ == "__main__":
    pytest.main(["-v", "-s", __file__])