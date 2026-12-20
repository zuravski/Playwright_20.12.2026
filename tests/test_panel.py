from playwright.sync_api import expect


def test_panel_without_login(page, base_url):
    page.goto(base_url + "panel.php")

    expect(page).to_have_url(base_url + "login.php")


def test_panel_with_login(page, base_url):
    page.goto(base_url + "login.php")

    page.get_by_label("Login", exact=True).fill("student")
    page.get_by_label("Hasło", exact=True).fill("Password123")
    page.get_by_role("button", name="Zaloguj").click()

    page.goto(base_url + "panel.php")

    expect(page.get_by_role(
        "heading", name="Panel użytkownika"
    )).to_be_visible()

    expect(page.get_by_text("Witaj, student!")).to_be_visible()


def test_logout(page, base_url):
    page.goto(base_url + "login.php")

    page.get_by_label("Login", exact=True).fill("student")
    page.get_by_label("Hasło", exact=True).fill("Password123")
    page.get_by_role("button", name="Zaloguj").click()

    page.get_by_role("link", name="Wyloguj").click()

    expect(page).to_have_url(base_url + "index.php")

    expect(page.get_by_role(
        "link", name="Wyloguj"
    )).to_have_count(0)