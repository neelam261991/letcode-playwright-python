class ElementsPage:
    def __init__(self, page):
        self.page = page
        self.url = "https://letcode.in" + "/elements"
        
        # Locators
        self.username_input = page.locator("input[name='username']")
        self.search_btn = page.locator("#search")
        self.user_image = page.locator("figure img")
        self.repo_links = page.locator("a[href*='github.com']")

    def navigate(self):
        self.page.goto(self.url)

    def search_github_user(self, username):
        self.username_input.fill(username)
        self.search_btn.click()
