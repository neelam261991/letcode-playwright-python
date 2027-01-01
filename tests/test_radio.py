from playwright.sync_api import Page
from pages.radio_page import RadioPage

def test_select_radio_buttons(page: Page):
    radio_page = RadioPage(page)
    radio_page.navigate()
    radio_page.select_any_one_yes()
    assert radio_page.yes_radio.is_checked() is True
    
    radio_page.select_only_one_option()
    assert radio_page.one_radio.is_checked() is True
    assert radio_page.two_radio.is_checked() is False

def test_find_which_radio_is_selected(page: Page):
    radio_page = RadioPage(page)
    radio_page.navigate()
    assert radio_page.is_bar_selected_by_default() is True
    assert radio_page.foo_radio.is_checked() is False

def test_confirm_last_radio_is_disabled(page: Page):
    radio_page = RadioPage(page)
    radio_page.navigate()
    assert radio_page.is_maybe_disabled() is True

def test_checkbox_uncheck_and_check(page: Page):
    radio_page = RadioPage(page)
    radio_page.navigate()
    radio_page.uncheck_remember_me()
    assert radio_page.remember_checkbox.is_checked() is False
    
    radio_page.accept_terms()
    assert radio_page.terms_checkbox.is_checked() is True
