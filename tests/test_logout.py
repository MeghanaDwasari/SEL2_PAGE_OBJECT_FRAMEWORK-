from src.pages.login_page import LoginPage
from src.pages.dashboard_page import DashboardPage

class TestLogout:

    def test_logout(self, driver, config):
        login = LoginPage(driver)
        login.login(config.username, config.password)

        dashboard = DashboardPage(driver)
        dashboard.logout()

        assert "You logged out of the secure area!" in driver.page_source