from locators import CheckboxesLocators
from pages.base_page import BasePage


class CheckboxesPage(BasePage):
    """Page Object cho trang /checkboxes."""

    PATH = "/checkboxes"

    def open_page(self):
        self.open(self.PATH)
        self.wait_for_all_present(CheckboxesLocators.ALL_CHECKBOXES)
        return self

    def get_checkbox_count(self):
        return len(self.wait_for_all_present(CheckboxesLocators.ALL_CHECKBOXES))

    def click_checkbox_1(self):
        self.click(CheckboxesLocators.CHECKBOX_1)

    def click_checkbox_2(self):
        self.click(CheckboxesLocators.CHECKBOX_2)

    def double_click_checkbox_1(self):
        self.click(CheckboxesLocators.CHECKBOX_1)
        self.click(CheckboxesLocators.CHECKBOX_1)

    def toggle_both_checkboxes(self):
        self.click_checkbox_1()
        self.click_checkbox_2()

    def is_checkbox_1_selected(self):
        return self.is_selected(CheckboxesLocators.CHECKBOX_1)

    def is_checkbox_2_selected(self):
        return self.is_selected(CheckboxesLocators.CHECKBOX_2)