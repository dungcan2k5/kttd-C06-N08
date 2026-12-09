# Ghi chú Tuần 10 (W2) – Kiểm thử Shadow DOM (`/shadowdom`)

**Nhóm:** C06-N08  
**Nhánh tuần:** `week-10`  

---

## 1. Ghi nhận học tập & Nhật ký sử dụng AI của 5 thành viên

### 1.1. Phùng Dũng (`dungcan2k5`) – _Issue 1: Setup Shadow DOM test structure & smoke test_

#### Điều đã học
- Nắm vững cấu trúc đóng gói của **Shadow DOM** trên trang `/shadowdom`: thẻ tùy biến `<my-paragraph>` đóng vai trò là **Shadow Host** gắn `open` Shadow Root từ `<template id="my-paragraph">` chứa `<p><slot name="my-text">My default text</slot></p>`.
- Biết cách sử dụng thuộc tính `.shadow_root` chuẩn của **Selenium 4** (không cần dùng JS hack cho thao tác cơ bản) kết hợp `WebDriverWait` + `By.CSS_SELECTOR` để truy xuất phần tử bên trong Shadow Root mà không dùng `time.sleep()`.
- Hiểu sự khác biệt giữa nội dung hiển thị được chiếu qua slot (`paragraph.text` trả về `"Let's have some different text!"`) và nội dung fallback mặc định nằm trong thẻ `<slot>` (`slot.text` trả về `"My default text"`).
- Tổ chức sẵn khung nhánh `week-10`, bộ khung hàm rỗng trong `tuan-10/test_shadow_dom.py` và các mục riêng trong `tuan-10/notes.md` để 5 thành viên làm song song trên nhánh riêng và merge vào `week-10` hạn chế tối đa xung đột.

#### Ghi chú sử dụng AI
- **Câu hỏi đã hỏi AI:** Trong Selenium 4, khi truy cập `.shadow_root` của `<my-paragraph>` trên trang `/shadowdom`, `p.text` và `slot.text` trả về giá trị gì và tại sao `WebDriverWait` cần dùng `By.CSS_SELECTOR` bên trong shadow root?
- **Tóm tắt câu trả lời:** `shadow_root.find_element()` trong WebDriver W3C ưu tiên `By.CSS_SELECTOR` (XPath không được hỗ trợ trực tiếp bên trong `ShadowRoot`). Trên `/shadowdom`, `p.text` trả về chuỗi đã được render từ nội dung projected slot (`"Let's have some different text!"`), còn `slot.text` trả về chuỗi fallback mặc định (`"My default text"`).
- **Đánh giá câu trả lời:** Chính xác, đã kiểm chứng trực tiếp bằng việc chạy `pytest -v tuan-10/test_shadow_dom.py` trên Chrome thực tế.
- **Điều hiểu thêm:** Không dùng `By.XPATH` bên trong `shadow_root` vì WebDriver sẽ báo lỗi `InvalidArgumentException` / không hỗ trợ; luôn dùng `By.CSS_SELECTOR`.

---

### 1.2. Ngô Quyết Thắng (`nqthang05`) – _Issue 2: Automate multiple elements & slot assertions in Shadow DOM_

#### Điều đã học
- *(TODO: nqthang05 điền nội dung)*

#### Ghi chú sử dụng AI
- **Câu hỏi đã hỏi AI:** *(TODO)*
- **Tóm tắt câu trả lời:** *(TODO)*
- **Đánh giá câu trả lời:** *(TODO)*
- **Điều hiểu thêm:** *(TODO)*

---

### 1.3. Nguyễn Phúc Hưng (`ismehwngg`) – _Issue 3: Implement Shadow DOM traversal via JavaScript execute_script_

#### Điều đã học
- *(TODO: ismehwngg điền nội dung)*

#### Ghi chú sử dụng AI
- **Câu hỏi đã hỏi AI:** *(TODO)*
- **Tóm tắt câu trả lời:** *(TODO)*
- **Đánh giá câu trả lời:** *(TODO)*
- **Điều hiểu thêm:** *(TODO)*

---

### 1.4. Lê Thị Nga (`Nga Thi Le`) – _Issue 4: Add negative & DOM isolation test cases for Shadow DOM_

#### Điều đã học
- *(TODO: Nga Thi Le điền nội dung)*

#### Ghi chú sử dụng AI
- **Câu hỏi đã hỏi AI:** *(TODO)*
- **Tóm tắt câu trả lời:** *(TODO)*
- **Đánh giá câu trả lời:** *(TODO)*
- **Điều hiểu thêm:** *(TODO)*

---

### 1.5. Nguyễn Tiến Dũng (`nguyendung1922005`) – _Issue 5: Run full regression suite (T6–T10) & verify HTML report_

#### Điều đã học
- Nắm vững quy trình thực thi **kiểm thử hồi quy toàn diện (Full Regression Suite)** bao phủ các tuần (`tuan-05`, `tuan-07`, `tuan-08`, `tuan-09`, `tuan-10`) chỉ trong một lệnh `pytest` duy nhất và xuất báo cáo HTML tự chứa (`--html=tuan-10/report.html --self-contained-html`).
- Biết cách truy vết lỗi hồi quy phát sinh sau khi gộp nhánh: phát hiện khối mã thừa gây `NameError: name 'invalid_file' is not defined` và thiếu cấu hình headless/CI trong `tuan-08/test_upload.py`, đồng thời phát hiện lỗi sai locator `(By.TAG_NAME, "h3")` trong `tuan-09/test_auth.py`.
- Hiểu tầm quan trọng của việc rà soát tính nhất quán liên mô-đun (cross-module audit): kiểm tra xung đột tên file/fixture, đồng bộ `requirements.txt` (`pytest-html>=4.0.0`), xử lý biến môi trường `HEADLESS=1` và tránh để thao tác chụp ảnh (`tuan-05/anh/*.png`) làm bẩn trạng thái Git.

#### Ghi chú sử dụng AI
- **Câu hỏi đã hỏi AI:** Vì sao `test_auth_valid` trong `tuan-09/test_auth.py` báo `AssertionError: assert 'Congratulations' in 'Basic Auth'` và `test_upload_invalid_file_fail_case` trong `tuan-08/test_upload.py` báo `NameError` dù dòng `assert` đầu đã đạt?
- **Tóm tắt câu trả lời:** Trên trang `/basic_auth` và `/digest_auth`, thẻ `<h3>` chỉ chứa tiêu đề (`"Basic Auth"` / `"Digest Auth"`), còn thông báo `"Congratulations! You must have the proper credentials."` nằm trong thẻ `<p>` thuộc `.example` (`.example p`). Ở `tuan-08/test_upload.py`, sau khi merge PR trước đó vẫn còn sót khối mã cũ dùng biến `invalid_file` chưa định nghĩa ngay phía dưới lệnh `assert` mới.
- **Đánh giá câu trả lời:** Chính xác; đã kiểm chứng bằng DOM thực tế trả về từ server và chạy lại `pytest` thành công ở cả chế độ thường lẫn `HEADLESS=1`.
- **Điều hiểu thêm:** Trước khi merge nhánh tuần vào `main`, bắt buộc phải chạy đủ mọi thư mục kiểm thử thực tế thay vì bỏ sót mô-đun (như `run_log.md` Tuần 9 trước đây chưa chạy `tuan-09/test_auth.py`), đồng thời kiểm tra lại `git status` để không commit nhầm các tệp ảnh bị ghi đè khi chạy test.

---

## 2. Tổng hợp kết quả chạy Regression (T6–T10)

### 2.1. Lệnh thực thi chuẩn

> **Lưu ý phạm vi T6–T10:** Thư mục `tuan-06` trên nhánh `week-06` chỉ chứa tài liệu thuyết trình (không có tệp kiểm thử `.py` và không nằm trên `main` / `week-10`), nên toàn bộ bộ kiểm thử tự động từ T6–T10 bao gồm `tuan-05`, `tuan-07`, `tuan-08`, `tuan-09` và `tuan-10/test_shadow_dom.py` (tổng cộng 21 test case được thu thập).

```bash
pytest -v tuan-05 tuan-07 tuan-08 tuan-09 tuan-10/test_shadow_dom.py --html=tuan-10/report.html --self-contained-html
```

### 2.2. Các lỗi, flaky test & xung đột phát hiện qua Regression Audit

1. **Lần chạy kiểm tra ban đầu trên `origin/week-10`:** `3 failed, 14 passed, 4 skipped` (`102.64s`).
2. **Chi tiết lỗi và khắc phục (đã sửa trên nhánh `t10-tiendung`):**
   - **`tuan-08/test_upload.py::test_upload_invalid_file_fail_case` (`NameError`):** Sót lại đoạn mã trùng lặp sau merge PR #70 tham chiếu biến `invalid_file` chưa khai báo ở nửa sau hàm, đồng thời fixture `driver()` bị mất cấu hình headless/CI (`--headless=new`, `--no-sandbox`, `--disable-dev-shm-usage`). Đã dọn bỏ đoạn mã thừa và khôi phục `ChromeOptions` hỗ trợ headless/CI.
   - **`tuan-09/test_auth.py::test_auth_valid[basic_auth]` & `[digest_auth]` (`AssertionError`):** Sai selector `(By.TAG_NAME, "h3")` (lấy tiêu đề `"Basic Auth"` / `"Digest Auth"`) thay vì `(By.CSS_SELECTOR, ".example p")` (lấy `"Congratulations! You must have the proper credentials."`). Đã sửa lại selector và bổ sung hỗ trợ `HEADLESS=1` cho `driver()`.
   - **`requirements.txt`:** Thiếu `pytest-html>=4.0.0` so với yêu cầu sinh báo cáo HTML. Đã bổ sung để cài đặt đồng bộ.
3. **Ghi nhận khác biệt liên mô-đun & tác dụng phụ:**
   - **Xung đột tên module / fixture:** Không có trùng tên file `test_*.py` hay xung đột fixture giữa `tuan-05`, `tuan-07`, `tuan-08`, `tuan-09`, `tuan-10`.
   - **Ghi đè ảnh minh chứng:** `tuan-05/test_login.py` ghi đè lại các ảnh đã theo dõi trong `tuan-05/anh/` (`tdung.png`, `nga.png`, `hwng.png`) mỗi lần chạy; cần khôi phục bằng `git checkout -- tuan-05/anh/` trước khi commit.
   - **Khác biệt `HEADLESS=1` trên Windows:** `tuan-05/test_login.py` và `tuan-07/test_checkboxes.py` mới bật `--headless=new` khi không phải Windows và thiếu `DISPLAY` (chưa đọc `HEADLESS=1` trên Windows như `tuan-08`, `tuan-09`, `tuan-10`).
4. **Trạng thái các Issue Tuần 10 của thành viên khác:**
   - Issue `#74` (`dungcan2k5`): Đã merge (`2 passed`).
   - Các Issue `#75` (`nqthang05`), `#76` (`ismehwngg`), `#77` (`Nga331`) hiện vẫn đang `open` và chưa có PR merge vào `week-10`, do đó 4 hàm test khung trong `tuan-10/test_shadow_dom.py` vẫn ở trạng thái `SKIPPED`. Cần chạy lại lệnh regression sau khi 3 PR này được merge vào `week-10` trước lúc chốt merge sang `main`.

### 2.3. Kết quả xác minh sau khi sửa

- **Kiểm tra headless (`HEADLESS=1`) cho 2 file đã sửa (`tuan-08/test_upload.py`, `tuan-09/test_auth.py`):** `7 passed in 37.70s`.
- **Chạy toàn bộ regression suite bằng một lệnh duy nhất (`tuan-05`, `tuan-07`, `tuan-08`, `tuan-09`, `tuan-10/test_shadow_dom.py`):**
  - Kết quả: **`17 passed, 4 skipped in 100.66s (0:01:40)`** (0 failed; 4 skipped là 4 ca `TODO` của `#75`, `#76`, `#77`).
  - Xác minh tệp báo cáo HTML: `tuan-10/report.html` tồn tại (`48,277` bytes), là tệp `--self-contained-html` đầy đủ CSS/JS và ghi nhận đúng `21` test (`17 Passed`, `4 Skipped`).
