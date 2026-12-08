# Ghi chú Tuần 11 – Refactor kiến trúc Page Object Model (POM)

**Nhóm:** C06-N08  
**Nhánh tuần:** `week-11`  

---

## 1. Ghi nhận học tập & Nhật ký sử dụng AI của 5 thành viên

### 1.1. Phùng Dũng (`dungcan2k5`) – _Issue #79: Build BasePage, pytest fixtures & LoginPage using POM_

#### Điều đã học
- Thiết kế và triển khai khung kiến trúc **Page Object Model (POM)** lõi gói gọn hoàn toàn trong thư mục `tuan-11/`:
  - `tuan-11/pages/base_page.py`: Lớp `BasePage` đóng gói tập trung `WebDriverWait` + `expected_conditions` (`open`, `find`, `find_all`, `find_present`, `click`, `type_text`, `get_text`, `wait_for_url_contains`, `take_screenshot`) và bộ helper truy cập Shadow DOM (`get_shadow_root`, `find_in_shadow_root`, `find_all_in_shadow_root`, `get_shadow_text`) với 0 lệnh `time.sleep()`.
  - `tuan-11/conftest.py`: Chuẩn hóa fixture `driver` & `base_url` dùng chung cho toàn bộ bộ test POM trong `tuan-11/` (hỗ trợ `--headless` CLI flag, biến môi trường `HEADLESS=1`, tự bật headless trên CI/Linux, bật `goog:loggingPrefs` cho Auth tests, tự động `quit()` khi teardown và tự đăng ký `tuan-11/` vào `sys.path`).
  - `tuan-11/locators.py`, `tuan-11/pages/login_page.py`, `tuan-11/test_login.py`: Tách toàn bộ locator `/login` vào `LoginLocators` và triển khai trọn 5 ca kiểm thử đăng nhập theo chuẩn POM.
- Khởi tạo sẵn các file khung rỗng cho thành viên khác trong `tuan-11/` (`pages/checkboxes_page.py`, `pages/upload_page.py`, `pages/auth_page.py`, `pages/shadow_dom_page.py`, `test_checkboxes.py`, `test_upload.py`, `test_auth.py`, `test_shadow_dom.py`) và các class locator riêng biệt trong `tuan-11/locators.py` giúp cả nhóm làm song song trên `week-11` hạn chế tối đa xung đột khi merge.

#### Ghi chú sử dụng AI
- **Câu hỏi đã hỏi AI:** Khi đặt toàn bộ `pages/`, `conftest.py`, `locators.py` và các file `test_*.py` vào bên trong `tuan-11/` (không tạo file cấu hình ở thư mục cha), làm sao để chạy `pytest -v tuan-11/` từ thư mục gốc mà vẫn import được `from pages.login_page import LoginPage` không bị `ModuleNotFoundError`?
- **Tóm tắt câu trả lời:** Pytest luôn nạp `tuan-11/conftest.py` trước khi thu thập các file test bên trong `tuan-11/`. Do đó, chỉ cần bổ sung `os.path.dirname(os.path.abspath(__file__))` vào `sys.path` ngay đầu `tuan-11/conftest.py` là mọi lệnh `pytest tuan-11/` từ gốc hay từ trong `tuan-11/` đều import được `pages` và `locators` mà không cần thêm file ra thư mục gốc.
- **Đánh giá câu trả lời:** Gọn gàng, giữ đúng quy tắc mỗi tuần nằm gọn trong `tuan-XX/`; đã kiểm chứng chạy thực tế `pytest -v --headless tuan-11/` thành công.
- **Điều hiểu thêm:** Bật sẵn `goog:loggingPrefs` (`performance: ALL`) trong `tuan-11/conftest.py` giúp `AuthPage` (Issue #81) tái sử dụng ngay fixture dùng chung mà không cần khai báo lại fixture riêng.

---

### 1.2. Ngô Quyết Thắng (`nqthang05`) – _Issue #80: Refactor Week 6 & Week 7 features to Page Object Model_

#### Điều đã học
- *(TODO: nqthang05 điền nội dung)*

#### Ghi chú sử dụng AI
- **Câu hỏi đã hỏi AI:** *(TODO)*
- **Tóm tắt câu trả lời:** *(TODO)*
- **Đánh giá câu trả lời:** *(TODO)*
- **Điều hiểu thêm:** *(TODO)*

---

### 1.3. Nguyễn Phúc Hưng (`ismehwngg`) – _Issue #81: Refactor Week 8 & Week 9 features to Page Object Model_

#### Điều đã học
- *(TODO: ismehwngg điền nội dung)*

#### Ghi chú sử dụng AI
- **Câu hỏi đã hỏi AI:** *(TODO)*
- **Tóm tắt câu trả lời:** *(TODO)*
- **Đánh giá câu trả lời:** *(TODO)*
- **Điều hiểu thêm:** *(TODO)*

---

### 1.4. Lê Thị Nga (`Nga Thi Le`) – _Issue #82: Refactor Week 10 Shadow DOM feature to ShadowDomPage_

#### Điều đã học
- *(TODO: Nga Thi Le điền nội dung)*

#### Ghi chú sử dụng AI
- **Câu hỏi đã hỏi AI:** *(TODO)*
- **Tóm tắt câu trả lời:** *(TODO)*
- **Đánh giá câu trả lời:** *(TODO)*
- **Điều hiểu thêm:** *(TODO)*

---

### 1.5. Nguyễn Tiến Dũng (`nguyendung1922005`) – _Issue #83: Verify 3x consecutive stability run & pytest HTML report_

#### Điều đã học
- *(TODO: nguyendung1922005 điền nội dung)*

#### Ghi chú sử dụng AI
- **Câu hỏi đã hỏi AI:** *(TODO)*
- **Tóm tắt câu trả lời:** *(TODO)*
- **Đánh giá câu trả lời:** *(TODO)*
- **Điều hiểu thêm:** *(TODO)*

---

## 2. Kết quả chạy kiểm chứng ổn định 3 lần liên tiếp (3x Stability Run)

*(TODO: nguyendung1922005 cập nhật kết quả sau khi toàn bộ PR POM được merge vào `week-11`)*

| Lượt chạy | Lệnh thực thi | Kết quả | Thời gian | Ghi chú |
| --- | --- | --- | --- | --- |
| Lần 1 | `pytest -v tuan-11/ --html=tuan-11/report.html --self-contained-html` | *(TODO)* | *(TODO)* | *(TODO)* |
| Lần 2 | `pytest -v tuan-11/ --html=tuan-11/report.html --self-contained-html` | *(TODO)* | *(TODO)* | *(TODO)* |
| Lần 3 | `pytest -v tuan-11/ --html=tuan-11/report.html --self-contained-html` | *(TODO)* | *(TODO)* | *(TODO)* |
