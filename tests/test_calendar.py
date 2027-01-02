from playwright.sync_api import expect
from pages.calendar_page import CalendarPage

def test_select_specific_date(page):
    calendar_page = CalendarPage(page)
    calendar_page.navigate()
    
    calendar_page.select_date("2027-01-15")
    expect(calendar_page.date_input).to_have_value("2027-01-15")

def test_update_selected_date(page):
    calendar_page = CalendarPage(page)
    calendar_page.navigate()
    
    calendar_page.select_date("2027-05-20")
    expect(calendar_page.date_input).to_have_value("2027-05-20")
    
    calendar_page.select_date("2027-12-25")
    expect(calendar_page.date_input).to_have_value("2027-12-25")
