from src.pages.login_page import LoginPage

class TestInvalidLogin:

    def test_invalid_login(self, driver):
        login = LoginPage(driver)
        login.login("wrong", "wrong")

        assert "Your username is invalid!" in driver.page_source