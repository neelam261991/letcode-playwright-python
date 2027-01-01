from playwright.sync_api import Page

class DropdownPage:
    def __init__(self, page: Page):
        self.page = page
        # Stable ID Locators
        self.fruits_dropdown = page.locator("#fruits")
        self.superheros_dropdown = page.locator("#superheros")
        self.language_dropdown = page.locator("#lang")
        self.country_dropdown = page.locator("#country")
        self.notification_text = page.locator("p.subtitle")

    def navigate(self):
        self.page.goto("https://letcode.in/dropdowns", wait_until="domcontentloaded")

    def select_fruit_by_text(self, fruit_name: str):
        self.fruits_dropdown.select_option(label=fruit_name)

    def select_multiple_superheros(self, values: list):
        self.superheros_dropdown.select_option(value=values)

    def select_last_language_and_get_all(self) -> list:
        all_options = self.language_dropdown.locator("option").all_inner_texts()
        self.language_dropdown.select_option(index=len(all_options) - 1)
        return all_options

    def select_country_by_value(self, country_value: str) -> str:
        self.country_dropdown.select_option(value=country_value)
        return self.country_dropdown.input_value()
