from playwright.sync_api import Page

class ButtonPage:
    def __init__(self, page: Page):
        self.page = page
        # Reliable Locators
        self.home_btn = page.locator("#home")
        self.position_btn = page.get_by_role("button", name="Find Location")
        self.color_btn = page.get_by_role("button", name="What is my color?")
        self.property_btn = page.get_by_role("button", name="How tall & fat I am?")
        self.disabled_btn = page.get_by_role("button", name="Disabled")
        self.hold_btn = page.locator("button#isDisabled").nth(1)

    def navigate(self):
        self.page.goto("https://letcode.in/button", wait_until="domcontentloaded")

    def click_goto_home(self):
        self.home_btn.click()

    def get_button_coordinates(self) -> dict:
        return self.position_btn.bounding_box()

    def get_button_color(self) -> str:
        return self.color_btn.evaluate("el => getComputedStyle(el).backgroundColor")

    def get_button_size(self) -> dict:
        return self.property_btn.bounding_box()

    def is_button_disabled(self) -> bool:
        return self.disabled_btn.is_disabled()

    def click_and_hold_button(self):
        self.hold_btn.click(delay=2000)
