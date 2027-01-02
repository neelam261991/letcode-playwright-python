class FramePage:
    def __init__(self, page):
        self.page = page
        self.url = "https://letcode.in" + "/frame/"
        
        # Outer Frame aur uske andar ke elements
        self.outer_frame = page.frame_locator("#firstFr")
        self.first_name_input = self.outer_frame.locator("input[name='fname']")
        self.last_name_input = self.outer_frame.locator("input[name='lname']")
        self.result_text = self.outer_frame.get_by_text("You have entered")
        
        # Inner Frame (Outer frame ke andar wala email iframe)
        self.inner_frame = self.outer_frame.frame_locator("iframe[src*='inner']")
        self.email_input = self.inner_frame.locator("input[name='email']")

    def navigate(self):
        self.page.goto(self.url)

    def fill_outer_frame_details(self, fname, lname):
        self.first_name_input.fill(fname)
        self.last_name_input.fill(lname)

    def fill_inner_frame_email(self, email):
        self.email_input.fill(email)
