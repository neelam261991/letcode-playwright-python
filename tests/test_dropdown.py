from playwright.sync_api import Page, expect
from pages.dropdown_page import DropdownPage

def test_select_apple_using_visible_text(page: Page):
    dropdown_page = DropdownPage(page)
    dropdown_page.navigate()
    dropdown_page.select_fruit_by_text("Apple")
    expect(page.get_by_text("You have selected Apple")).to_be_visible()

def test_select_multiple_superheros(page: Page):
    dropdown_page = DropdownPage(page)
    dropdown_page.navigate()
    dropdown_page.select_multiple_superheros(["aq", "bt"])
    expect(page.get_by_text("You have selected", exact=False).last).to_be_visible()

def test_select_last_programming_language(page: Page):
    dropdown_page = DropdownPage(page)
    dropdown_page.navigate()
    languages = dropdown_page.select_last_language_and_get_all()
    assert len(languages) > 0
    assert "C#" in languages[-1]

def test_select_india_using_value(page: Page):
    dropdown_page = DropdownPage(page)
    dropdown_page.navigate()
    selected = dropdown_page.select_country_by_value("India")
    assert selected == "India"
