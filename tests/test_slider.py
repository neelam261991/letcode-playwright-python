from playwright.sync_api import expect
from pages.slider_page import SliderPage

def test_slider_word_limit_update(page):
    slider_page = SliderPage(page)
    slider_page.navigate()
    
    before_text = slider_page.word_limit_text.inner_text()
    slider_page.move_slider_right(steps=5)
    after_text = slider_page.word_limit_text.inner_text()
    
    assert before_text != after_text

def test_fetch_countries_matching_slider(page):
    slider_page = SliderPage(page)
    slider_page.navigate()
    
    slider_page.move_slider_right(steps=3)
    slider_page.fetch_countries()
    expect(slider_page.countries_text).to_be_visible()
    assert len(slider_page.get_countries_list()) >= 2
