from playwright.sync_api import expect
from pages.frame_page import FramePage

def test_outer_frame_inputs(page):
    frame_page = FramePage(page)
    frame_page.navigate()
    frame_page.fill_outer_frame_details("Neelam", "Kumari")
    expect(frame_page.result_text).to_contain_text("Neelam")
    expect(frame_page.result_text).to_contain_text("Kumari")

def test_nested_inner_frame_email(page):
    frame_page = FramePage(page)
    frame_page.navigate()
    frame_page.fill_outer_frame_details("Neelam", "Kumari")
    frame_page.fill_inner_frame_email("neelam@example.com")
    expect(frame_page.email_input).to_have_value("neelam@example.com")
