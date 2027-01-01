from playwright.sync_api import Page

class RadioPage:
    def __init__(self, page: Page):
        self.page = page
        # Stable IDs & Locators
        self.yes_radio = page.locator("#yes")
        self.one_radio = page.locator("#one")
        self.two_radio = page.locator("#two")
        self.bug_yes_radio = page.locator("#nobug")
        self.bug_no_radio = page.locator("#bug")
        self.foo_radio = page.locator("#foo")
        self.bar_radio = page.locator("#notfoo")
        self.maybe_radio = page.locator("#maybe")
        self.remember_checkbox = page.get_by_label("Remember me")
        self.terms_checkbox = page.get_by_label("I agree to the")

    def navigate(self):
        self.page.goto("https://letcode.in/radio", wait_until="domcontentloaded")

    def select_any_one_yes(self):
        self.yes_radio.check()

    def select_only_one_option(self):
        self.one_radio.check()

    def is_bar_selected_by_default(self) -> bool:
        return self.bar_radio.is_checked()

    def is_maybe_disabled(self) -> bool:
        return self.maybe_radio.is_disabled()

    def uncheck_remember_me(self):
        if self.remember_checkbox.is_checked():
            self.remember_checkbox.uncheck()

    def accept_terms(self):
        self.terms_checkbox.check()
