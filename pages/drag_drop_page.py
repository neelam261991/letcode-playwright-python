class DragDropPage:
    def __init__(self, page):
        self.page = page
        self.url = "http://letcode.in" + "/droppable/"
        
        # Exact visible text se Source aur Target locators
        self.draggable_box = page.get_by_text("Drag me to my target")
        self.droppable_target = page.locator("#droppable")

    def navigate(self):
        self.page.goto(self.url, wait_until="domcontentloaded")

    def perform_drag_and_drop(self):
        self.draggable_box.drag_to(self.droppable_target)
