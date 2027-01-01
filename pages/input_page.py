from playwright.sync_api import Page

class InputPage:
    def __init__(self, page: Page):
        self.page = page
        # Locators
        self.full_name_input = page.locator("#fullName")
        self.append_input = page.locator("#join")
        self.get_me_input = page.locator("#getMe")
        self.clear_me_input = page.locator("#clearMe")
        self.no_edit_input = page.locator("#noEdit")
        self.dont_write_input = page.locator("#dontwrite")

    def navigate(self):
        self.page.goto("https://letcode.in")

    def enter_full_name(self, name: str):
        self.full_name_input.fill(name)

    def append_text_and_tab(self, text: str):
        self.append_input.press("End")
        self.append_input.type(text)
        self.append_input.press("Tab")

    def get_inside_value(self) -> str:
        return self.get_me_input.get_attribute("value")

    def clear_text(self):
        self.clear_me_input.clear()

    def is_edit_disabled(self) -> bool:
        return self.no_edit_input.is_disabled()

    def is_readonly(self) -> bool:
        return self.dont_write_input.get_attribute("readonly") is not None

    def navigate(self):
        self.page.goto("https://letcode.in/edit", wait_until="domcontentloaded")
