from playwright.sync_api import expect
from uuid import uuid4


def open_records(page, base_url):
    page.goto(base_url + "login.php")

    page.get_by_label("Login", exact=True).fill("student")
    page.get_by_label("Hasło", exact=True).fill("Password123")
    page.get_by_role("button", name="Zaloguj").click()

    page.goto(base_url + "records.php")


def test_records_list(page, base_url):
    open_records(page, base_url)

    expect(page.get_by_role("table")).to_be_visible()
    expect(page.get_by_text("Anna Kowalska", exact=True)).to_be_visible()
    expect(page.get_by_text("Jan Nowak", exact=True)).to_be_visible()


def test_search_name(page, base_url):
    open_records(page, base_url)

    page.get_by_label(
        "Szukaj po imieniu, nazwisku lub e-mailu"
    ).fill("Anna")

    page.get_by_role("button", name="Szukaj").click()

    expect(page.get_by_text("Anna Kowalska", exact=True)).to_be_visible()
    expect(page.get_by_text("Jan Nowak", exact=True)).to_have_count(0)


def test_search_surname(page, base_url):
    open_records(page, base_url)

    page.get_by_label(
        "Szukaj po imieniu, nazwisku lub e-mailu"
    ).fill("Nowak")

    page.get_by_role("button", name="Szukaj").click()

    expect(page.get_by_text("Jan Nowak", exact=True)).to_be_visible()
    expect(page.get_by_text("Anna Kowalska", exact=True)).to_have_count(0)


def test_search_email(page, base_url):
    open_records(page, base_url)

    page.get_by_label(
        "Szukaj po imieniu, nazwisku lub e-mailu"
    ).fill("anna.kowalska@")

    page.get_by_role("button", name="Szukaj").click()

    expect(page.get_by_text(
        "anna.kowalska@example.test", exact=True
    )).to_be_visible()

    expect(page.get_by_text("Jan Nowak", exact=True)).to_have_count(0)


def test_clear_search(page, base_url):
    open_records(page, base_url)

    count = page.locator("tbody tr").count()

    page.get_by_label(
        "Szukaj po imieniu, nazwisku lub e-mailu"
    ).fill("jan.nowak@example.test")

    page.get_by_role("button", name="Szukaj").click()

    expect(page.locator("tbody tr")).to_have_count(1)

    page.get_by_role("link", name="Wyczyść").click()

    expect(page.locator("tbody tr")).to_have_count(count)


def test_delete_record(page, base_url):
    page.goto(base_url + "register.php")

    email = f"tester.{uuid4().hex}@example.test"

    page.get_by_label("Imię i nazwisko").fill("Test Usuwania")
    page.get_by_label("Adres e-mail").fill(email)
    page.get_by_label("Hasło", exact=True).fill("Password123")
    page.get_by_role("radio", name="Uczeń").check()
    page.get_by_label("Miasto").select_option("wroclaw")
    page.get_by_role("checkbox", name="Akceptuję regulamin").check()
    page.get_by_role("button", name="Zarejestruj").click()

    expect(page.get_by_text("Dane zostały zapisane")).to_be_visible()

    open_records(page, base_url)

    page.get_by_label(
        "Szukaj po imieniu, nazwisku lub e-mailu"
    ).fill(email)

    page.get_by_role("button", name="Szukaj").click()

    row = page.get_by_role("row").filter(has_text=email)

    expect(row.get_by_role("button", name="Usuń")).to_be_visible()

    page.once("dialog", lambda dialog: dialog.accept())
    row.get_by_role("button", name="Usuń").click()

    expect(page.get_by_text("Rekord został usunięty")).to_be_visible()
    expect(page.get_by_text(email, exact=True)).to_have_count(0)


def test_records_without_login(page, base_url):
    page.goto(base_url + "records.php")

    expect(page).to_have_url(base_url + "login.php")
