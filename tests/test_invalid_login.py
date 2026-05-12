from pages.login_page import LoginPage

def test_invalid_login(page):

    login = LoginPage(page)

    login.navigate()
    login.login("wrong_user", "wrong_pass")

    assert "Epic sadface" in login.get_error_message()
    assert "inventory" not in page.url