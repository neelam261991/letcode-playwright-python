from playwright.sync_api import expect
from pages.table_page import TablePage

def test_shopping_table_total_calculation(page):
    table_page = TablePage(page)
    table_page.navigate()
    
    calculated_sum = table_page.calculate_shopping_total()
    displayed_total = table_page.get_displayed_total()
    assert calculated_sum == displayed_total

def test_mark_attendance_in_table(page):
    table_page = TablePage(page)
    table_page.navigate()
    
    raj_checkbox = table_page.mark_present_by_last_name("Raj")
    expect(raj_checkbox).to_be_checked()
