class CalendarPage:
    def __init__(self, page):
        self.page = page
        self.url = "http://letcode.in" + "/calendar"
        
        # Date input aur selected output ke locators
        self.date_input = page.locator("input[type='date']").first
        self.selected_date_text = page.get_by_text("You have selected", exact=False)

    def navigate(self):
        self.page.goto(self.url, wait_until="domcontentloaded")

    def select_date(self, yyyy_mm_dd):
        self.date_input.fill(yyyy_mm_dd)
