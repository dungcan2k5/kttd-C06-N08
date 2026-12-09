from selenium.webdriver.common.by import By


class CheckboxesLocators:
    """Tập trung toàn bộ locator cho trang /checkboxes (Tuần 7)."""

    FORM = (By.ID, "checkboxes")
    ALL_CHECKBOXES = (By.CSS_SELECTOR, "#checkboxes input[type='checkbox']")
    CHECKBOX_1 = (By.XPATH, "//form[@id='checkboxes']/input[1]")
    CHECKBOX_2 = (By.XPATH, "//form[@id='checkboxes']/input[2]")