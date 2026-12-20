from playwright.sync_api import expect
from uuid import uuid4


def fill_registration(page, base_url, password):
    page.goto(base_url + "register.php")

    email = f"student.{uuid4().hex}@example.test"

    page.get_by_label("Imię i nazwisko").fill("Jan Kowalski")
    page.get_by_label("Adres e-mail").fill(email)
    page.get_by_label("Hasło", exact=True).fill(password)
    page.get_by_role("radio", name="Uczeń").check()
    page.get_by_label("Miasto").select_option("wroclaw")

    return email


def test_registration_fields(page, base_url):
    page.goto(base_url + "register.php")

    page.get_by_label("Imię i nazwisko").fill("Jan Kowalski")
    page.get_by_label("Adres e-mail").fill("student@example.test")
    page.get_by_label("Hasło", exact=True).fill("Password123")

    expect(page.get_by_label("Imię i nazwisko")).to_have_value("Jan Kowalski")
    expect(page.get_by_label("Adres e-mail")).to_have_value("student@example.test")
    expect(page.get_by_label("Hasło", exact=True)).to_have_value("Password123")


def test_radio(page, base_url):
    page.goto(base_url + "register.php")

    page.get_by_role("radio", name="Uczeń").check()
    expect(page.get_by_role("radio", name="Uczeń")).to_be_checked()

    page.get_by_role("radio", name="Nauczyciel").check()

    expect(page.get_by_role("radio", name="Nauczyciel")).to_be_checked()
    expect(page.get_by_role("radio", name="Uczeń")).not_to_be_checked()


def test_select(page, base_url):
    page.goto(base_url + "register.php")

    page.get_by_label("Miasto").select_option("wroclaw")

    expect(page.get_by_label("Miasto")).to_have_value("wroclaw")


def test_checkbox(page, base_url):
    page.goto(base_url + "register.php")

    checkbox = page.get_by_role("checkbox", name="Akceptuję regulamin")

    checkbox.check()
    expect(checkbox).to_be_checked()

    checkbox.uncheck()
    expect(checkbox).not_to_be_checked()


def test_valid_registration(page, base_url):
    fill_registration(page, base_url, "Test1234")

    page.get_by_role("checkbox", name="Akceptuję regulamin").check()
    page.get_by_role("button", name="Zarejestruj").click()

    expect(page.get_by_text("Dane zostały zapisane")).to_be_visible()


def test_password_3_characters(page, base_url):
    email = fill_registration(page, base_url, "abc")

    page.get_by_role("checkbox", name="Akceptuję regulamin").check()
    page.get_by_role("button", name="Zarejestruj").click()

    expect(page.get_by_text("Dane zostały zapisane")).to_have_count(0)
    expect(page.get_by_label("Adres e-mail")).to_have_value(email)


def test_password_7_characters(page, base_url):
    email = fill_registration(page, base_url, "Test123")

    page.get_by_role("checkbox", name="Akceptuję regulamin").check()
    page.get_by_role("button", name="Zarejestruj").click()

    expect(page.get_by_text("Dane zostały zapisane")).to_have_count(0)
    expect(page.get_by_label("Adres e-mail")).to_have_value(email)


def test_registration_without_checkbox(page, base_url):
    email = fill_registration(page, base_url, "Password123")

    page.get_by_role("button", name="Zarejestruj").click()

    expect(page.get_by_text("Dane zostały zapisane")).to_have_count(0)
    expect(page.get_by_label("Adres e-mail")).to_have_value(email)


def test_invalid_email(page, base_url):
    fill_registration(page, base_url, "Password123")

    page.get_by_label("Adres e-mail").fill("invalidemail")

    page.get_by_role("checkbox", name="Akceptuję regulamin").check()
    page.get_by_role("button", name="Zarejestruj").click()

    expect(page.get_by_text("Dane zostały zapisane")).to_have_count(0)
    expect(page.get_by_label("Adres e-mail")).to_have_value("invalidemail")


def test_empty_name(page, base_url):
    fill_registration(page, base_url, "Password123")

    page.get_by_label("Imię i nazwisko").fill("")

    page.get_by_role("checkbox", name="Akceptuję regulamin").check()
    page.get_by_role("button", name="Zarejestruj").click()

    expect(page.get_by_text("Podaj imię i nazwisko")).to_be_visible()