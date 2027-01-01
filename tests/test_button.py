from playwright.sync_api import Page
from pages.button_page import ButtonPage

def test_button_goto_home_and_back(page: Page):
    btn_page = ButtonPage(page)
    btn_page.navigate()
    btn_page.click_goto_home()
    assert page.url == "https://letcode.in/"
    page.go_back()
    assert "letcode.in/button" in page.url

def test_button_position(page: Page):
    btn_page = ButtonPage(page)
    btn_page.navigate()
    box = btn_page.get_button_coordinates()
    assert box["x"] > 0 and box["y"] > 0

def test_button_color(page: Page):
    btn_page = ButtonPage(page)
    btn_page.navigate()
    color = btn_page.get_button_color()
    assert "rgb" in color

def test_button_width_and_height(page: Page):
    btn_page = ButtonPage(page)
    btn_page.navigate()
    size = btn_page.get_button_size()
    assert size["width"] > 0 and size["height"] > 0

def test_button_disabled_and_hold(page: Page):
    btn_page = ButtonPage(page)
    btn_page.navigate()
    assert btn_page.is_button_disabled() is True
    btn_page.click_and_hold_button()
    assert "Button has been long pressed" in btn_page.hold_btn.inner_text()
