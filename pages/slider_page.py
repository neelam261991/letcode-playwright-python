class SliderPage:
    def __init__(self, page):
        self.page = page
        self.url = "http://letcode.in" + "/slider"
        
        self.slider_input = page.locator("input[type='range']").first
        self.word_limit_text = page.get_by_text("Word limit", exact=False)
        self.get_countries_btn = page.get_by_role("button", name="Get Countries")
        # Button ke baad jo countries text aata hai
        self.countries_text = page.locator("p").filter(has_text="-").first

    def navigate(self):
        self.page.goto(self.url, wait_until="domcontentloaded")

    def move_slider_right(self, steps=5):
        self.slider_input.focus()
        for _ in range(steps):
            self.page.keyboard.press("ArrowRight")

    def fetch_countries(self):
        self.get_countries_btn.click()

    def get_countries_list(self):
        text = self.countries_text.inner_text().strip()
        return [c.strip() for c in text.split("-") if c.strip()]
