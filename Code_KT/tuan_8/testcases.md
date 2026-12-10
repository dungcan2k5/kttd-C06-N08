# WEEK 8: Đặc tả Kịch bản Kiểm thử (Test Cases) – Đẩy & Tải File (Upload & Download)

- **Hệ thống kiểm thử (AUT):** [The Internet Herokuapp](https://the-internet.herokuapp.com)
- **Màn hình / Endpoint:** `/upload`, `/download`
- **Tệp mã nguồn kiểm thử:** `test_upload.py` (TC01–TC03), `test_download.py` (TC04–TC06)
- **Công cụ & Framework:** Python, Selenium WebDriver, Pytest
- **Hàm / Kỹ thuật đặc tả áp dụng:** `send_keys`, `os.path.abspath`, `ChromeOptions`, `add_experimental_option`, `WebDriverWait`, `os.path.exists`

---

## Bảng tổng hợp Test Cases

| Mã TC | Tên kịch bản kiểm thử | Hàm Pytest & Tệp nguồn | Phân loại | Kết quả Pytest kỳ vọng |
| :--- | :--- | :--- | :--- | :---: |
| **TC01** | Tải lên tệp văn bản hợp lệ (`.txt`) | `test_upload_valid_file` (`test_upload.py`) | Positive (Happy Path) | **PASSED** |
| **TC02** | Bấm Upload khi chưa chọn tệp nào | `test_upload_empty_file_fail_case` (`test_upload.py`) | Negative / Fail Case | **FAILED** |
| **TC03** | Tải lên tệp định dạng thực thi không hợp lệ (`.exe`) | `test_upload_invalid_file_fail_case` (`test_upload.py`) | Negative / Fail Case | **FAILED** |
| **TC04** | Tải xuống tệp đầu tiên trong danh sách | `test_download_first_file` (`test_download.py`) | Positive (Happy Path) | **PASSED** |
| **TC05** | Tải xuống tệp thứ hai khác trong danh sách | `test_download_second_file` (`test_download.py`) | Positive (Functional) | **PASSED** |
| **TC06** | Truy cập URL tải tệp không tồn tại trên máy chủ | `test_download_non_existent_file_negative` (`test_download.py`) | Negative (Error Handling) | **PASSED** |

---

## Phần A: Chức năng Đẩy tệp lên (`test_upload.py` – `/upload`)

### TC01: Tải lên tệp văn bản hợp lệ (Positive)

- **Hàm tự động hóa:** `test_upload_valid_file`
- **URL:** `https://the-internet.herokuapp.com/upload`
- **Mục tiêu:** Xác nhận người dùng có thể chọn một tệp `.txt` hợp lệ, tải lên máy chủ và nhận thông báo thành công cùng đúng tên tệp đã gửi.
- **Hàm Selenium / Python sử dụng:** `os.path.abspath`, `os.path.exists`, `WebDriverWait`, `EC.presence_of_element_located`, `send_keys`, `EC.visibility_of_element_located`.
- **Điều kiện tiên quyết:** Tệp tạm `kiem_thu_nhom08.txt` được tạo sẵn và tồn tại trên hệ thống (`os.path.exists(file_path) == True`).

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng tới trang `/upload` và truyền đường dẫn tệp vào ô chọn tệp | `file_input.send_keys(file_path)` | Ô `#file-upload` nhận đúng đường dẫn tuyệt đối của tệp `kiem_thu_nhom08.txt`. |
| 2 | Bấm nút **Upload** để gửi biểu mẫu lên máy chủ | `upload_button.click()` | Trình duyệt gửi yêu cầu tải tệp lên và chuyển sang trang kết quả. |
| 3 | Kiểm tra tiêu đề và tên tệp hiển thị trên trang kết quả | `h3`, `#uploaded-files` | Tiêu đề hiển thị `"File Uploaded!"` và `#uploaded-files` hiển thị chính xác `"kiem_thu_nhom08.txt"` (**PASSED**). |

---

### TC02: Bấm Upload khi chưa chọn tệp nào (Fail Case)

- **Hàm tự động hóa:** `test_upload_empty_file_fail_case`
- **URL:** `https://the-internet.herokuapp.com/upload`
- **Mục tiêu:** Kiểm tra khả năng ràng buộc dữ liệu đầu vào khi người dùng bỏ trống ô chọn tệp và bấm nút `Upload`.
- **Hàm Selenium / Python sử dụng:** `WebDriverWait`, `EC.element_to_be_clickable`, `click()`.
- **Điều kiện tiên quyết:** Trang `/upload` tải xong ở trạng thái mặc định (chưa chọn tệp).

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Mở trang `/upload` và để trống ô `#file-upload` | Không gọi `send_keys` | Ô chọn tệp ở trạng thái rỗng (`No file chosen`). |
| 2 | Bấm trực tiếp vào nút **Upload** | `upload_button.click()` | Hệ thống phải chặn gửi biểu mẫu và hiển thị thông báo `"No file was chosen"`. *(Thực tế: máy chủ lỗi 500 `"Internal Server Error"` $\rightarrow$ Pytest báo **FAILED**)*. |

---

### TC03: Tải lên tệp định dạng thực thi không hợp lệ `.exe` (Fail Case)

- **Hàm tự động hóa:** `test_upload_invalid_file_fail_case`
- **URL:** `https://the-internet.herokuapp.com/upload`
- **Mục tiêu:** Kiểm tra hệ thống có từ chối tệp thực thi nguy hiểm (`.exe`) khi người dùng cố tình tải lên hay không.
- **Hàm Selenium / Python sử dụng:** `os.path.abspath`, `os.path.exists`, `WebDriverWait`, `send_keys`, `EC.visibility_of_element_located`.
- **Điều kiện tiên quyết:** Tệp thử nghiệm `virus_gia.exe` được tạo trong thư mục tạm `tmp_path`.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Truyền đường dẫn tuyệt đối của tệp `virus_gia.exe` vào `#file-upload` | `file_input.send_keys(file_path)` | Ô chọn tệp nhận đường dẫn tệp `virus_gia.exe`. |
| 2 | Bấm nút **Upload** và kiểm tra thông báo phản hồi | `upload_button.click()`, kiểm tra thẻ `h3` | Hệ thống phải từ chối tệp `.exe` và báo `"Unsupported file format"`. *(Thực tế: trang mẫu chấp nhận mọi loại tệp và hiện `"File Uploaded!"` $\rightarrow$ Pytest báo **FAILED**)*. |

---

## Phần B: Chức năng Tải tệp xuống (`test_download.py` – `/download`)

### TC04: Tải xuống tệp đầu tiên trong danh sách (Positive)

- **Hàm tự động hóa:** `test_download_first_file`
- **URL:** `https://the-internet.herokuapp.com/download`
- **Mục tiêu:** Xác nhận trình duyệt tự động tải tệp về thư mục cấu hình mà không hiện hộp thoại lưu file và tệp tải về có dữ liệu hợp lệ.
- **Hàm Selenium / Python sử dụng:** `ChromeOptions`, `add_experimental_option`, `WebDriverWait`, `os.path.abspath`, `os.path.exists`.
- **Điều kiện tiên quyết:** `ChromeOptions` đã cấu hình `download.default_directory` trỏ về thư mục tạm và `download.prompt_for_download = False`.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng tới `/download` và lấy danh sách liên kết tệp | `#content .example a` | Hiển thị danh sách liên kết tệp; chọn tệp đầu tiên (ưu tiên `.txt`). |
| 2 | Click vào liên kết tệp để bắt đầu tải xuống | `target_link.click()` | Trình duyệt tự động tải tệp mà không mở cửa sổ chọn thư mục. |
| 3 | Chờ quá trình tải hoàn tất và kiểm tra tệp trên ổ đĩa | `os.path.exists(expected_path)` | Tệp xuất hiện tại `download_dir`, không còn đuôi `.crdownload` và dung lượng `> 0` bytes (**PASSED**). |

---

### TC05: Tải xuống tệp thứ hai khác trong danh sách (Positive)

- **Hàm tự động hóa:** `test_download_second_file`
- **URL:** `https://the-internet.herokuapp.com/download`
- **Mục tiêu:** Xác nhận khả năng tải xuống một tệp khác (khác với tệp ở TC04) và lưu đúng tên tệp gốc trên hệ thống tệp cục bộ.
- **Hàm Selenium / Python sử dụng:** `ChromeOptions`, `add_experimental_option`, `WebDriverWait`, `os.path.abspath`, `os.path.exists`.
- **Điều kiện tiên quyết:** Trang `/download` có tối thiểu 2 liên kết tệp tải xuống.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Mở trang `/download` và chọn liên kết tệp thứ hai | `links` (ưu tiên định dạng khác `.txt` nếu có) | Lấy được tên tệp thứ hai và đường dẫn đích tuyệt đối `expected_path`. |
| 2 | Click liên kết tệp thứ hai và chờ tệp ghi xong xuống đĩa | `target_link.click()`, `os.path.exists(expected_path)` | Tệp tồn tại trong thư mục tải xuống, dung lượng `> 0` bytes và tên tệp khớp với liên kết trên web (**PASSED**). |

---

### TC06: Truy cập URL tải tệp không tồn tại trên máy chủ (Negative)

- **Hàm tự động hóa:** `test_download_non_existent_file_negative`
- **URL:** `https://the-internet.herokuapp.com/download/tep_khong_ton_tai_99999.txt`
- **Mục tiêu:** Xác nhận khi người dùng truy cập một đường dẫn tải tệp không tồn tại, máy chủ trả về thông báo lỗi và trình duyệt không lưu tệp rỗng/lỗi về thư mục cục bộ.
- **Hàm Selenium / Python sử dụng:** `WebDriverWait`, `os.path.abspath`, `os.path.exists`.
- **Điều kiện tiên quyết:** Tên tệp `tep_khong_ton_tai_99999.txt` không tồn tại trên máy chủ.

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng trực tiếp tới URL của tệp không tồn tại | `driver.get(".../download/tep_khong_ton_tai_99999.txt")` | Máy chủ phản hồi trang lỗi (`"Not Found"` hoặc `"Internal Server Error"`). |
| 2 | Kiểm tra thư mục tải xuống cục bộ | `os.path.exists(expected_path)` | Trả về `False` — không có tệp nào được lưu về máy (**PASSED**). |