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

- _(TODO: nqthang05 điền nội dung)_

#### Ghi chú sử dụng AI

- **Câu hỏi đã hỏi AI:** _(TODO)_
- **Tóm tắt câu trả lời:** _(TODO)_
- **Đánh giá câu trả lời:** _(TODO)_
- **Điều hiểu thêm:** _(TODO)_

---

### 1.3. Nguyễn Phúc Hưng (`ismehwngg`) – _Issue #81: Refactor Week 8 & Week 9 features to Page Object Model_

#### Điều đã học

- Nắm vững cách tách biệt hoàn toàn locator (`UploadLocators`, `AuthLocators` trong `tuan-11/locators.py`), logic thao tác trang (`UploadPage`, `AuthPage` kế thừa `BasePage`) và kịch bản kiểm thử (`test_upload.py`, `test_auth.py`).
- Biết cách tái sử dụng các phương thức bọc `WebDriverWait` sẵn có của `BasePage` (`open`, `find_present`, `click`, `get_text`) để loại bỏ mã lặp lại và đảm bảo 0 lệnh `time.sleep()`.
- Hiểu cách đọc Chrome Performance Log (`driver.get_log("performance")`) với sự kiện `Network.responseReceived` để xác minh mã trạng thái HTTP `401 Unauthorized` cho các ca kiểm thử sai thông tin ở `/basic_auth` và `/digest_auth`.

#### Ghi chú sử dụng AI

- **Câu hỏi đã hỏi AI:** Khi refactor `/basic_auth` và `/digest_auth` sang POM, làm sao kiểm tra được ca sai thông tin đăng nhập (HTTP `401`) bằng `driver.get_log("performance")` đã bật sẵn trong `conftest.py`?
- **Tóm tắt câu trả lời:** Parse JSON từ từng bản ghi trong `self.driver.get_log("performance")`, lọc các sự kiện có `method == "Network.responseReceived"` và kiểm tra `endpoint` nằm trong `response["url"]` để trích xuất mã `status` (`401`).
- **Đánh giá câu trả lời:** Chính xác, tận dụng trực tiếp cấu hình `goog:loggingPrefs` có sẵn trong `tuan-11/conftest.py` mà không cần thêm thư viện ngoài.
- **Điều hiểu thêm:** Khi áp dụng POM, file test chỉ cần gọi hàm nghiệp vụ và `assert`, giúp mã nguồn ngắn gọn, dễ đọc và dễ bảo trì khi DOM thay đổi.

---

### 1.4. Lê Thị Nga (`Nga Thi Le`) – _Issue #82: Refactor Week 10 Shadow DOM feature to ShadowDomPage_

#### Điều đã học

- _(TODO: Nga Thi Le điền nội dung)_

#### Ghi chú sử dụng AI

- **Câu hỏi đã hỏi AI:** _(TODO)_
- **Tóm tắt câu trả lời:** _(TODO)_
- **Đánh giá câu trả lời:** _(TODO)_
- **Điều hiểu thêm:** _(TODO)_

---

### 1.5. Nguyễn Tiến Dũng (`nguyendung1922005`) – _Issue #83: Verify 3x consecutive stability run & pytest HTML report_

#### Điều đã học

- _(TODO: nguyendung1922005 điền nội dung)_

#### Ghi chú sử dụng AI

- **Câu hỏi đã hỏi AI:** _(TODO)_
- **Tóm tắt câu trả lời:** _(TODO)_
- **Đánh giá câu trả lời:** _(TODO)_
- **Điều hiểu thêm:** _(TODO)_

---

## 2. Kết quả chạy kiểm chứng ổn định 3 lần liên tiếp (3x Stability Run)

_(TODO: nguyendung1922005 cập nhật kết quả sau khi toàn bộ PR POM được merge vào `week-11`)_

| Lượt chạy | Lệnh thực thi                                                         | Kết quả  | Thời gian | Ghi chú  |
| --------- | --------------------------------------------------------------------- | -------- | --------- | -------- |
| Lần 1     | `pytest -v tuan-11/ --html=tuan-11/report.html --self-contained-html` | _(TODO)_ | _(TODO)_  | _(TODO)_ |
| Lần 2     | `pytest -v tuan-11/ --html=tuan-11/report.html --self-contained-html` | _(TODO)_ | _(TODO)_  | _(TODO)_ |
| Lần 3     | `pytest -v tuan-11/ --html=tuan-11/report.html --self-contained-html` | _(TODO)_ | _(TODO)_  | _(TODO)_ |
