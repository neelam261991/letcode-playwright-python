class AlertPage:
    def __init__(self, page):
        self.page = page
        self.url = "https://letcode.in/alert/"



        
        # Buttons ke Locators
        self.simple_alert_btn = page.locator("#accept")
        self.confirm_alert_btn = page.locator("#confirm")
        self.prompt_alert_btn = page.locator("#prompt")
        self.modern_alert_btn = page.locator("#modern")
        
        # Prompt text aur Modern alert close button
        self.my_name_text = page.locator("#myName")
        self.modern_close_btn = page.locator("button[aria-label='close']")

    def navigate(self):
        self.page.goto(self.url)

    def handle_simple_alert(self):
        # Alert aane par accept karega
        self.page.once("dialog", lambda dialog: dialog.accept())
        self.simple_alert_btn.click()

    def handle_confirm_alert(self, action="accept"):
        # Confirm alert ko accept ya dismiss karega
        if action == "accept":
            self.page.once("dialog", lambda dialog: dialog.accept())
        else:
            self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.confirm_alert_btn.click()

    def handle_prompt_alert(self, text):
        # Prompt mein text likh kar accept karega
        self.page.once("dialog", lambda dialog: dialog.accept(text))
        self.prompt_alert_btn.click()

    def open_modern_alert(self):
        # Yeh normal HTML popup hota hai, browser dialog nahi
        self.modern_alert_btn.click()

    def close_modern_alert(self):
        self.modern_close_btn.click()
