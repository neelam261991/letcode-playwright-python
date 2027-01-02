from playwright.sync_api import expect
from pages.elements_page import ElementsPage

def test_search_github_profile(page):
    elements_page = ElementsPage(page)
    elements_page.navigate()
    
    # GitHub username search karein aur naam + repo links check karein
    elements_page.search_github_user("ortonikc")
    expect(page.get_by_text("Koushik", exact=False).first).to_be_visible()
    expect(elements_page.repo_links.first).to_be_visible()

def test_dynamic_repo_list_count(page):
    elements_page = ElementsPage(page)
    elements_page.navigate()
    
    # Aapka GitHub profile search karein aur GitHub repo links check karein
    elements_page.search_github_user("neelam261991")
    expect(elements_page.repo_links.first).to_be_visible()
    assert elements_page.repo_links.count() >= 1
