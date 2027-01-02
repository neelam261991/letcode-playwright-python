class TablePage:
    def __init__(self, page):
        self.page = page
        self.url = "http://letcode.in" + "/table"

        
        # Shopping List Table (#shopping) ke locators
        self.shopping_price_cells = page.locator("#shopping tbody tr td:nth-child(2)")
        self.shopping_total_cell = page.locator("#shopping tfoot td:nth-child(2)")
        
        # Attendance Table (#simpletable) ke locators
        self.attendance_rows = page.locator("#simpletable tbody tr")

    def navigate(self):
        self.page.goto(self.url)

    def calculate_shopping_total(self):
        prices = self.shopping_price_cells.all_inner_texts()
        return sum(int(price.strip()) for price in prices)

    def get_displayed_total(self):
        return int(self.shopping_total_cell.inner_text().strip())

    def mark_present_by_last_name(self, last_name):
        # Jis row mein last_name likha hai, uska checkbox pakdein
        target_row = self.attendance_rows.filter(has_text=last_name)
        checkbox = target_row.locator("input[type='checkbox']")
        checkbox.check()
        return checkbox
