from playwright.sync_api import expect


def test_home_page_opens(page):
    page.goto("http://localhost/playwright-learning/")

    assert page.title() != ""


def test_home_heading(page):
    page.goto("http://localhost/playwright-learning/")

    expect(page.get_by_role(
        "heading", name="Testuj. Sprawdzaj. Znajduj błędy."
    )).to_be_visible()


def test_start_link(page):
    page.goto("http://localhost/playwright-learning/")

    page.get_by_role("link", name="Start", exact=True).click()

    assert page.url == "http://localhost/playwright-learning/index.php"


def test_login_link(page):
    page.goto("http://localhost/playwright-learning/")

    page.get_by_role("link", name="Logowanie", exact=True).click()

    assert page.url == "http://localhost/playwright-learning/login.php"


def test_register_link(page):
    page.goto("http://localhost/playwright-learning/")

    page.get_by_role("link", name="Rejestracja", exact=True).click()

    assert page.url == "http://localhost/playwright-learning/register.php"


def test_contact_link(page):
    page.goto("http://localhost/playwright-learning/")

    page.get_by_role("link", name="Kontakt", exact=True).click()

    assert page.url == "http://localhost/playwright-learning/contact.php"


def test_start_testing_button(page):
    page.goto("http://localhost/playwright-learning/")

    page.get_by_role("link", name="Rozpocznij testowanie").click()

    assert page.url == "http://localhost/playwright-learning/login.php"
