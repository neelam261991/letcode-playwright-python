class WindowPage:
    def __init__(self, page):
        self.page = page
        self.url = "https://letcode.in" + "/window"

        
        # Buttons ke Locators
        self.home_btn = page.locator("#home")
        self.multi_window_btn = page.locator("#multi")

    def navigate(self):
        self.page.goto(self.url)

    def open_single_window(self):
        with self.page.expect_popup() as popup_info:
            self.home_btn.click()
        new_page = popup_info.value
        new_page.wait_for_load_state()
        return new_page

    def open_multiple_windows(self):
        # Multiple tabs khulne ka wait karne ke liye context.pages use karte hain
        self.multi_window_btn.click()
        self.page.wait_for_timeout(2000)
        return self.page.context.pages
