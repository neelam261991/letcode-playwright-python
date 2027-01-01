from playwright.sync_api import Page
from pages.input_page import InputPage

def test_letcode_input_fields(page: Page):
    input_page = InputPage(page)
    
    # 1. Website kholein
    input_page.navigate()
    
    # 2. Full name type karein
    input_page.enter_full_name("Neelam Kumari")
    
    # 3. Text ke aage kuch aur jodein aur Tab dabayein
    input_page.append_text_and_tab(" QA Tester")
    
    # 4. Box ke andar kya likha hai check karein
    value = input_page.get_inside_value()
    assert value == "ortonikc"
    
    # 5. Box ka text clear karein
    input_page.clear_text()
    assert input_page.clear_me_input.input_value() == ""
    
    # 6. Check karein ki field disabled hai
    assert input_page.is_edit_disabled() is True
    
    # 7. Check karein ki field readonly hai
    assert input_page.is_readonly() is True
