from playwright.sync_api import expect
from pages.alert_page import AlertPage

def test_simple_alert(page):
    alert_page = AlertPage(page)
    alert_page.navigate()
    alert_page.handle_simple_alert()

def test_confirm_alert_dismiss(page):
    alert_page = AlertPage(page)
    alert_page.navigate()
    alert_page.handle_confirm_alert(action="dismiss")

def test_prompt_alert(page):
    alert_page = AlertPage(page)
    alert_page.navigate()
    alert_page.handle_prompt_alert("Neelam")
    expect(alert_page.my_name_text).to_have_text("Your name is: Neelam")

def test_modern_alert(page):
    alert_page = AlertPage(page)
    alert_page.navigate()
    alert_page.open_modern_alert()
    expect(alert_page.modern_close_btn).to_be_visible()
    alert_page.close_modern_alert()
    expect(alert_page.modern_close_btn).to_be_hidden()
