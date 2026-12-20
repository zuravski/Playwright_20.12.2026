from playwright.sync_api import expect


def test_home_page_opens(page):
    page.goto("http://localhost/playwright-learning/")

    expect(page).to_have_title("Strona główna | WebTest Lab")
