from playwright.sync_api import expect


def test_login_form(page, base_url):
    page.goto(base_url + "login.php")

    expect(page.get_by_label("Login", exact=True)).to_be_visible()
    expect(page.get_by_label("Hasło", exact=True)).to_be_visible()

    page.get_by_label("Login", exact=True).fill("student")
    page.get_by_label("Hasło", exact=True).fill("Password123")

    expect(page.get_by_label("Login", exact=True)).to_have_value("student")
    expect(page.get_by_label("Hasło", exact=True)).to_have_value("Password123")


def test_valid_login(page, base_url):
    page.goto(base_url + "login.php")

    page.get_by_label("Login", exact=True).fill("student")
    page.get_by_label("Hasło", exact=True).fill("Password123")
    page.get_by_role("button", name="Zaloguj").click()

    expect(page).to_have_url(base_url + "panel.php")


def test_invalid_password(page, base_url):
    page.goto(base_url + "login.php")

    page.get_by_label("Login", exact=True).fill("student")
    page.get_by_label("Hasło", exact=True).fill("wrongpassword")
    page.get_by_role("button", name="Zaloguj").click()

    expect(page.get_by_text(
        "Nieprawidłowy login lub hasło"
    )).to_be_visible()

    expect(page).to_have_url(base_url + "login.php")


def test_invalid_login(page, base_url):
    page.goto(base_url + "login.php")

    page.get_by_label("Login", exact=True).fill("wronguser")
    page.get_by_label("Hasło", exact=True).fill("Password123")
    page.get_by_role("button", name="Zaloguj").click()

    expect(page.get_by_text(
        "Nieprawidłowy login lub hasło"
    )).to_be_visible()

    expect(page).to_have_url(base_url + "login.php")


def test_empty_login(page, base_url):
    page.goto(base_url + "login.php")

    page.get_by_label("Hasło", exact=True).fill("Password123")
    page.get_by_role("button", name="Zaloguj").click()

    expect(page.get_by_text("Podaj login")).to_be_visible()


def test_empty_password(page, base_url):
    page.goto(base_url + "login.php")

    page.get_by_label("Login", exact=True).fill("student")
    page.get_by_role("button", name="Zaloguj").click()

    expect(page.get_by_text("Podaj hasło")).to_be_visible()


def test_empty_fields(page, base_url):
    page.goto(base_url + "login.php")

    page.get_by_role("button", name="Zaloguj").click()

    expect(page.get_by_text("Podaj login")).to_be_visible()