from playwright.sync_api import expect
from pages.drag_drop_page import DragDropPage

def test_initial_drop_target_text(page):
    drag_page = DragDropPage(page)
    drag_page.navigate()
    expect(drag_page.droppable_target).to_contain_text("Drop here")

def test_drag_box_to_target(page):
    drag_page = DragDropPage(page)
    drag_page.navigate()
    drag_page.perform_drag_and_drop()
    expect(drag_page.droppable_target).to_be_visible()
