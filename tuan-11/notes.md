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
- Nắm vững quy trình kiểm tra tuân thủ kiến trúc **Page Object Model (POM)** trên toàn thư mục `tuan-11/`: xác nhận `pages/`, `conftest.py`, `locators.py` và các file `test_*.py` đều nằm gọn trong `tuan-11/` (không đặt file POM ra thư mục gốc), toàn bộ tương tác Selenium đi qua `WebDriverWait` + `expected_conditions` trong `BasePage` (0 `time.sleep()`, 0 `implicitly_wait()`), và file kiểm thử `tuan-11/test_login.py` không chứa raw locator hay gọi trực tiếp `find_element`.
- Biết cách thực thi kiểm chứng tính ổn định qua **3 lần chạy liên tiếp (3x consecutive stability run)** bằng lệnh chuẩn `pytest -v tuan-11/ --html=tuan-11/report.html --self-contained-html` nhằm phát hiện sớm các lỗi flaky hoặc bất đồng bộ timing trước khi chốt nhánh tuần.
- Hiểu cách đọc và đối chiếu báo cáo `pytest-html` tự chứa (`--self-contained-html`): kiểm tra số lượng ca `Passed` / `Skipped` / `Failed` / `Errors` và thời gian từng test case trong `tuan-11/report.html`.

#### Ghi chú sử dụng AI
- **Câu hỏi đã hỏi AI:** Khi các Issue `#80`, `#81`, `#82` của thành viên khác chưa được merge vào `week-11`, làm thế nào để kiểm chứng Issue `#83` trên `tuan-11/` mà không làm phát sinh xung đột (merge conflict) với nhánh của các bạn?
- **Tóm tắt câu trả lời:** Giữ nguyên các file khung `TODO` có `@pytest.mark.skip` của `#80`–`#82`, chỉ rà soát (audit) mã nguồn POM đã có trong `tuan-11/`, chạy 3 lượt liên tiếp để xác minh toàn bộ ca đã triển khai đạt `0 failed` / `0 error`, đồng thời ghi nhận rõ trong `tuan-11/notes.md` phạm vi thực tế và yêu cầu chạy lại sau khi `#80`–`#82` merge xong trước lúc gộp `week-11` vào `main`.
- **Đánh giá câu trả lời:** Phù hợp với quy trình làm việc nhóm bằng nhánh riêng (`t11-tiendung` -> `week-11`) và nhất quán với cách xử lý ở Tuần 10 (`#78`).
- **Điều hiểu thêm:** Nhờ `tuan-11/conftest.py` tự chèn `_WEEK11_DIR` vào `sys.path` và `.gitignore` loại trừ `__pycache__`, việc chạy `pytest -v tuan-11/ --html=tuan-11/report.html --self-contained-html` từ thư mục gốc vừa import được `pages.*` / `locators`, vừa giữ sạch thư mục gốc lẫn `git status`.

---

## 2. Kết quả chạy kiểm chứng ổn định 3 lần liên tiếp (3x Stability Run)

### 2.1. Kết quả rà soát (POM Audit) trong `tuan-11/`

- **Phạm vi thư mục:** Toàn bộ file POM Tuần 11 (`conftest.py`, `locators.py`, `pages/*.py`, `test_*.py`, `notes.md`, `report.html`) đều nằm gọn trong `tuan-11/`; thư mục gốc của repo sạch sẽ, không chứa `pages/`, `conftest.py`, `locators.py` hay file test thừa.
- **Tuân thủ POM & đồng bộ hóa (`tuan-11/`):**
  - `time.sleep()` / `implicitly_wait()`: **0** lần sử dụng trong toàn bộ `tuan-11/`.
  - Raw locator / `find_element()` trực tiếp trong file `test_*.py`: **0** (`tuan-11/test_login.py` gọi hoàn toàn qua `LoginPage` và `LoginLocators`).
  - Lỗi timing phát sinh khi chạy thực tế: **0** (cả 5 test case `LoginPage` chạy ổn định qua 3 lần liên tiếp).
- **Trạng thái các Issue thành viên khác trên `origin/week-11` tại thời điểm chạy:**
  - Issue `#79` (`dungcan2k5`): Đã merge (`PR #85`) — 5 test case trong `tuan-11/test_login.py` chạy thực tế và đạt 100%.
  - Các Issue `#80` (`nqthang05` – Checkboxes), `#81` (`ismehwngg` – File Upload & Basic/Digest Auth), `#82` (`Nga331` – Shadow DOM) hiện vẫn đang `open` và chưa có PR merge vào `week-11`, do đó **11 test case khung (`TODO`)** trong `test_checkboxes.py` (3), `test_upload.py` (2), `test_auth.py` (4), `test_shadow_dom.py` (2) giữ nguyên trạng thái `SKIPPED`. Cần chạy lại 3x sau khi `#80`–`#82` được merge vào `week-11` trước khi merge `week-11` vào `main`.

### 2.2. Bảng kết quả 3 lần chạy liên tiếp (2026-12-09)

| Lượt chạy | Lệnh thực thi | Kết quả | Thời gian | Ghi chú |
| --- | --- | --- | --- | --- |
| Lần 1 (14:52:30) | `pytest -v tuan-11/ --html=tuan-11/report.html --self-contained-html` | **5 passed, 11 skipped, 0 failed** (`EXIT_CODE=0`) | `32.68s` | 5/5 test `LoginPage` pass; 11 stub `#80`–`#82` skipped |
| Lần 2 (14:53:03) | `pytest -v tuan-11/ --html=tuan-11/report.html --self-contained-html` | **5 passed, 11 skipped, 0 failed** (`EXIT_CODE=0`) | `32.40s` | Kết quả đồng nhất 100% với Lần 1 |
| Lần 3 (14:53:37) | `pytest -v tuan-11/ --html=tuan-11/report.html --self-contained-html` | **5 passed, 11 skipped, 0 failed** (`EXIT_CODE=0`) | `32.53s` | Xuất báo cáo cuối `tuan-11/report.html` (`44,873` bytes) |

- **Xác minh báo cáo HTML (`tuan-11/report.html`):** Sinh lúc `09-Dec-2026 at 14:54:10` bởi `pytest-html v4.2.0` (`--self-contained-html`), ghi nhận `0 Failed, 5 Passed, 11 Skipped, 0 Errors` (`5 tests took 00:00:33.`).
