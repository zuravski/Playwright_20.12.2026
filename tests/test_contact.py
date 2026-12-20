from playwright.sync_api import expect


def test_contact_fields(page, base_url):
    page.goto(base_url + "contact.php")

    page.get_by_label("Imię", exact=True).fill("Jan")
    page.get_by_label("Adres e-mail").fill("jan@example.test")
    page.get_by_label("Temat wiadomości").select_option("question")
    page.get_by_label("Treść wiadomości").fill("Wiadomość testowa")

    expect(page.get_by_label("Imię", exact=True)).to_have_value("Jan")
    expect(page.get_by_label("Adres e-mail")).to_have_value("jan@example.test")
    expect(page.get_by_label("Temat wiadomości")).to_have_value("question")
    expect(page.get_by_label("Treść wiadomości")).to_have_value("Wiadomość testowa")


def test_valid_contact(page, base_url):
    page.goto(base_url + "contact.php")

    page.get_by_label("Imię", exact=True).fill("Jan")
    page.get_by_label("Adres e-mail").fill("jan@example.test")
    page.get_by_label("Temat wiadomości").select_option("question")
    page.get_by_label("Treść wiadomości").fill("Wiadomość testowa")

    page.get_by_role("button", name="Wyślij wiadomość").click()

    expect(page.get_by_role("status")).to_be_visible()
    expect(page.get_by_role("status")).not_to_contain_text("Nie udało")


def test_short_message(page, base_url):
    page.goto(base_url + "contact.php")

    page.get_by_label("Imię", exact=True).fill("Jan")
    page.get_by_label("Adres e-mail").fill("jan@example.test")
    page.get_by_label("Temat wiadomości").select_option("question")
    page.get_by_label("Treść wiadomości").fill("Test")

    page.get_by_role("button", name="Wyślij wiadomość").click()

    expect(page.get_by_text(
        "Wiadomość musi mieć co najmniej 10 znaków"
    )).to_be_visible()