import os
import pytest
# import time  # Bỏ comment dòng này khi cần dùng time.sleep() để demo trực quan
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

DOWNLOAD_URL = "https://the-internet.herokuapp.com/download"


@pytest.fixture
def driver(tmp_path):
    # Lấy đường dẫn tuyệt đối tới thư mục tải xuống tạm thời cho từng testcase
    download_dir = os.path.abspath(str(tmp_path))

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

    # Cấu hình tự động tải và lưu tệp vào download_dir, không hiện popup hỏi nơi lưu
    prefs = {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "safebrowsing.enabled": True,
    }
    chrome_options.add_experimental_option("prefs", prefs)
    chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])

    # Bật Performance Log để theo dõi HTTP response.
    chrome_options.set_capability(
        "goog:loggingPrefs",
        {"performance": "ALL"}
    )

    browser = webdriver.Chrome(options=chrome_options)
    # Gắn thuộc tính download_dir vào đối tượng browser để các hàm test truy xuất
    browser.download_dir = download_dir

    yield browser

    # input("\nNhấn Enter để đóng trình duyệt...")  # Bỏ comment nếu muốn giữ trình duyệt khi demo
    # Đóng trình duyệt sau khi mỗi test kết thúc.
    browser.quit()


def test_download_first_file(driver):
    """
    TC04 (Pass Case): Tải xuống tệp đầu tiên trong danh sách trên trang /download.
    Kết quả kỳ vọng khi chạy pytest: PASSED.
    """
    wait = WebDriverWait(driver, 15)
    driver.get(DOWNLOAD_URL)

    # Bước 1: Chờ danh sách liên kết tệp tải về hiển thị
    links = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "#content .example a")))
    assert len(links) > 0, "Lỗi: Không tìm thấy liên kết tệp nào trên trang /download"

    # Ưu tiên chọn tệp .txt nếu có, nếu không lấy tệp đầu tiên trong danh sách
    txt_links = [link for link in links if link.text.strip().lower().endswith(".txt")]
    target_link = txt_links[0] if txt_links else links[0]

    filename = target_link.text.strip()
    expected_path = os.path.abspath(os.path.join(driver.download_dir, filename))
    # time.sleep(1.5)  # Bỏ comment để quan sát danh sách tệp trước khi bấm tải

    # Bước 2: Click liên kết để kích hoạt tải tệp tự động
    target_link.click()

    # Bước 3: Chờ bằng WebDriverWait đến khi tệp tồn tại, tải xong (.crdownload biến mất) và có dữ liệu
    wait.until(
        lambda d: os.path.exists(expected_path)
        and not os.path.exists(expected_path + ".crdownload")
        and os.path.getsize(expected_path) > 0
    )
    # time.sleep(1.5)  # Bỏ comment để quan sát trạng thái sau khi tải xong

    # Bước 4: Xác nhận tệp đã được lưu trên ổ đĩa và không bị rỗng
    assert os.path.exists(expected_path), f"Lỗi: Không tìm thấy tệp '{filename}' tại {expected_path}"
    assert os.path.getsize(expected_path) > 0, f"Lỗi: Tệp '{filename}' tải về bị rỗng (0 bytes)"

    print(f"\n[PASS] TC04: Tải tệp '{filename}' thành công ({os.path.getsize(expected_path)} bytes)!")


def test_download_second_file(driver):
    """
    TC05 (Pass Case): Tải xuống một tệp khác (khác với tệp ở TC04) trên trang /download.
    Kết quả kỳ vọng khi chạy pytest: PASSED.
    """
    wait = WebDriverWait(driver, 15)
    driver.get(DOWNLOAD_URL)

    # Bước 1: Lấy danh sách các liên kết tệp trên trang
    links = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "#content .example a")))
    assert len(links) >= 2, "Lỗi: Trang /download cần ít nhất 2 tệp để kiểm thử tải tệp thứ hai"

    # Chọn tệp khác với tệp đầu tiên (ưu tiên tệp không phải .txt nếu có)
    non_txt_links = [link for link in links if not link.text.strip().lower().endswith(".txt")]
    target_link = non_txt_links[0] if non_txt_links else links[1]

    filename = target_link.text.strip()
    expected_path = os.path.abspath(os.path.join(driver.download_dir, filename))
    # time.sleep(1.5)  # Bỏ comment để quan sát liên kết tệp thứ hai trước khi tải

    # Bước 2: Click tải tệp về thư mục cấu hình
    target_link.click()

    # Bước 3: Chờ tệp hoàn tất quá trình ghi xuống ổ đĩa
    wait.until(
        lambda d: os.path.exists(expected_path)
        and not os.path.exists(expected_path + ".crdownload")
        and os.path.getsize(expected_path) > 0
    )
    # time.sleep(1.5)  # Bỏ comment để quan sát sau khi hoàn tất tải

    # Bước 4: Xác nhận tệp tồn tại đúng tên và dung lượng hợp lệ
    assert os.path.exists(expected_path), f"Lỗi: Tệp '{filename}' không tồn tại trong thư mục tải xuống"
    assert os.path.basename(expected_path) == filename, "Lỗi: Tên tệp lưu trên đĩa không khớp với tên trên web"

    print(f"\n[PASS] TC05: Tải tệp thứ hai '{filename}' thành công!")


def test_download_non_existent_file_negative(driver):
    """
    TC06 (Negative Case): Truy cập trực tiếp URL của một tệp không tồn tại trên máy chủ.
    Xác nhận máy chủ trả về lỗi và không có tệp rác nào được tải về thư mục local.
    Kết quả kỳ vọng khi chạy pytest: PASSED.
    """
    wait = WebDriverWait(driver, 10)
    missing_filename = "tep_khong_ton_tai_99999.txt"
    expected_path = os.path.abspath(os.path.join(driver.download_dir, missing_filename))

    # Bước 1: Điều hướng trực tiếp tới đường dẫn tải tệp không tồn tại
    driver.get(f"{DOWNLOAD_URL}/{missing_filename}")

    # Bước 2: Chờ nội dung phản hồi từ máy chủ hiển thị
    wait.until(lambda d: "Not Found" in d.page_source or "Internal Server Error" in d.page_source)
    # time.sleep(1.5)  # Bỏ comment để quan sát trang báo lỗi trên trình duyệt

    # Bước 3: Xác nhận máy chủ báo lỗi và không lưu tệp nào về máy
    assert "Not Found" in driver.page_source or "Internal Server Error" in driver.page_source, (
        "Lỗi: Máy chủ không trả về thông báo lỗi khi tải tệp không tồn tại"
    )
    assert os.path.exists(expected_path) is False, (
        f"Lỗi: Tệp '{missing_filename}' không tồn tại nhưng vẫn xuất hiện trong thư mục tải xuống!"
    )

    print("\n[PASS] TC06: Xác nhận không tải tệp khi đường dẫn không tồn tại thành công!")


if __name__ == "__main__":
    pytest.main(["-v", "-s", __file__])