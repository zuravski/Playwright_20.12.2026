from playwright.sync_api import expect


def test_home_page_opens(page, base_url):
    page.goto(base_url + "index.php")

    expect(page).to_have_title("Strona główna | WebTest Lab")


def test_home_heading(page, base_url):
    page.goto(base_url + "index.php")

    expect(page.get_by_role(
        "heading", name="Testuj. Sprawdzaj. Znajduj błędy."
    )).to_be_visible()


def test_start_link(page, base_url):
    page.goto(base_url + "index.php")

    page.get_by_role("link", name="Start", exact=True).click()

    expect(page).to_have_url(base_url + "index.php")


def test_login_link(page, base_url):
    page.goto(base_url + "index.php")

    page.get_by_role("link", name="Logowanie", exact=True).click()

    expect(page).to_have_url(base_url + "login.php")


def test_register_link(page, base_url):
    page.goto(base_url + "index.php")

    page.get_by_role("link", name="Rejestracja", exact=True).click()

    expect(page).to_have_url(base_url + "register.php")


def test_contact_link(page, base_url):
    page.goto(base_url + "index.php")

    page.get_by_role("link", name="Kontakt", exact=True).click()

    expect(page).to_have_url(base_url + "contact.php")


def test_start_testing_button(page, base_url):
    page.goto(base_url + "index.php")

    page.get_by_role("link", name="Rozpocznij testowanie").click()

    expect(page).to_have_url(base_url + "login.php")