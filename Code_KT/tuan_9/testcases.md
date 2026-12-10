# WEEK 9: Đặc tả Kịch bản Kiểm thử (Test Cases) – Xác thực Basic & Digest

- **Hệ thống kiểm thử (AUT):** [The Internet Herokuapp](https://the-internet.herokuapp.com)
- **Màn hình / Endpoint:** `/basic_auth`, `/digest_auth`
- **Tệp mã nguồn kiểm thử:** `test_auth.py`
- **Công cụ & Framework:** Python, Selenium WebDriver, Pytest, Chrome Performance Logging
- **Hàm / Thuộc tính đặc tả áp dụng:** `get (URL dạng https://user:pass@...)`, `title`, `page_source`, `current_url`, `find_element`, `text`

---

## Bảng tổng hợp Test Cases

| Mã TC | Tên kịch bản kiểm thử | Hàm Pytest & Tham số | Phân loại | Kết quả kỳ vọng |
| :--- | :--- | :--- | :--- | :---: |
| **TC01** | Xác thực Basic Auth với tài khoản hợp lệ (`admin:admin`) | `test_auth_valid[basic_auth]` | Positive | **PASSED** |
| **TC02** | Xác thực Digest Auth với tài khoản hợp lệ (`admin:admin`) | `test_auth_valid[digest_auth]` | Positive | **PASSED** |
| **TC03** | Xác thực Basic Auth với tài khoản không hợp lệ (`wrong:wrong`) | `test_auth_invalid[basic_auth]` | Negative | **PASSED** |
| **TC04** | Xác thực Digest Auth với tài khoản không hợp lệ (`wrong:wrong`) | `test_auth_invalid[digest_auth]` | Negative | **PASSED** |
| **TC05** | Truy cập `/basic_auth` không kèm thông tin đăng nhập | `test_auth_no_credentials[basic_auth]` | Negative | **PASSED** |
| **TC06** | Truy cập `/digest_auth` không kèm thông tin đăng nhập | `test_auth_no_credentials[digest_auth]` | Negative | **PASSED** |

---

## Chi tiết từng nhóm kịch bản kiểm thử

### TC01 & TC02: Xác thực thành công với thông tin hợp lệ (`admin:admin`)

- **Hàm tự động hóa:** `test_auth_valid[basic_auth]` (TC01), `test_auth_valid[digest_auth]` (TC02)
- **URL:** `https://admin:admin@the-internet.herokuapp.com/basic_auth` và `/digest_auth`
- **Mục tiêu:** Xác nhận trình duyệt gửi thông tin xác thực qua URL thành công, máy chủ trả về mã HTTP `200` và hiển thị đầy đủ nội dung trang được bảo vệ.
- **Hàm / Thuộc tính sử dụng:** `driver.get()`, `find_element()`, `.text`, `driver.title`, `driver.page_source`, `driver.current_url`.
- **Điều kiện tiên quyết:** Trình duyệt Chrome bật `goog:loggingPrefs` (`performance: ALL`).

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng tới URL có chèn sẵn tài khoản hợp lệ | `driver.get("https://admin:admin@.../basic_auth")` | Trình duyệt tự động xác thực và tải trang thành công. |
| 2 | Định vị thẻ tiêu đề `h3` và đoạn văn bản `.example p` | `find_element()`, `.text` | `h3.text` là `"Basic Auth"` (hoặc `"Digest Auth"`), `p.text` chứa `"Congratulations! You must have the proper credentials."`. |
| 3 | Kiểm tra thông tin trang và mã trạng thái HTTP | `title`, `page_source`, `current_url`, Performance Log | `title == "The Internet"`, `current_url` khớp endpoint (đã ẩn `admin:admin@`), nhận mã HTTP `200`. |

---

### TC03 & TC04: Từ chối truy cập khi thông tin đăng nhập sai (`wrong:wrong`)

- **Hàm tự động hóa:** `test_auth_invalid[basic_auth]` (TC03), `test_auth_invalid[digest_auth]` (TC04)
- **URL:** `https://wrong:wrong@the-internet.herokuapp.com/basic_auth` và `/digest_auth`
- **Mục tiêu:** Xác nhận khi người dùng cung cấp sai tên đăng nhập hoặc mật khẩu, máy chủ từ chối xác thực với mã lỗi HTTP `401 Unauthorized` và không hiển thị nội dung bảo mật.
- **Hàm / Thuộc tính sử dụng:** `driver.get()`, `driver.page_source`, `driver.title`, `driver.current_url`.
- **Điều kiện tiên quyết:** Trình duyệt Chrome bật `goog:loggingPrefs` (`performance: ALL`).

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Điều hướng tới URL kèm tài khoản không hợp lệ | `driver.get("https://wrong:wrong@.../basic_auth")` | Máy chủ từ chối thông tin xác thực sai. |
| 2 | Kiểm tra mã HTTP response và nội dung trang | Performance Log, `page_source`, `title`, `current_url` | Nhận mã HTTP `401`, `"Congratulations"` không có trong `page_source`, `title != "The Internet"`. |

---

### TC05 & TC06: Từ chối truy cập khi không cung cấp thông tin đăng nhập

- **Hàm tự động hóa:** `test_auth_no_credentials[basic_auth]` (TC05), `test_auth_no_credentials[digest_auth]` (TC06)
- **URL:** `https://the-internet.herokuapp.com/basic_auth` và `/digest_auth`
- **Mục tiêu:** Xác nhận hệ thống không cho phép truy cập ẩn danh vào các endpoint yêu cầu xác thực Basic/Digest.
- **Hàm / Thuộc tính sử dụng:** `driver.get()`, `driver.page_source`, `driver.current_url`.
- **Điều kiện tiên quyết:** Trình duyệt Chrome ở phiên làm việc mới (chưa lưu cache thông tin đăng nhập).

| Bước | Hành động thực hiện | Dữ liệu / Thao tác | Kết quả mong đợi |
| :---: | :--- | :--- | :--- |
| 1 | Truy cập trực tiếp URL không chứa `user:pass@` | `driver.get("https://.../basic_auth")` | Máy chủ yêu cầu xác thực và phản hồi mã lỗi `401`. |
| 2 | Kiểm tra mã HTTP response và nội dung mã nguồn trang | Performance Log, `page_source`, `current_url` | Nhận mã HTTP `401`, `"Congratulations"` không xuất hiện trong `page_source`. |