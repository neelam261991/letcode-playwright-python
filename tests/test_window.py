import re
from playwright.sync_api import expect
from pages.window_page import WindowPage

def test_single_new_tab(page):
    window_page = WindowPage(page)
    window_page.navigate()
    
    # Naya tab open karein aur uska URL check karein
    child_tab = window_page.open_single_window()
    expect(child_tab).to_have_url(re.compile(r".*/test"))
    
    # Child tab band karke parent tab par wapas aayein
    child_tab.close()
    expect(page).to_have_url(re.compile(r".*/window"))

def test_multiple_tabs(page):
    window_page = WindowPage(page)
    window_page.navigate()
    
    # Multiple tabs kholein aur total count check karein
    all_pages = window_page.open_multiple_windows()
    assert len(all_pages) >= 3
    
    # Saare naye tabs close karein (index 0 main page hai)
    for tab in all_pages[1:]:
        tab.close()
    assert len(page.context.pages) == 1
