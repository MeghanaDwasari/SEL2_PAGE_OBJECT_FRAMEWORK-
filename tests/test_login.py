from src.pages.login_page import LoginPage
from src.pages.dashboard_page import DashboardPage
from src.utils.decorators import capture_screenshot_on_fail

class TestLogin:

    @capture_screenshot_on_fail
    def test_valid_login(self, driver, config):
        login = LoginPage(driver)
        login.login(config.username, config.password)

        dashboard = DashboardPage(driver)
        assert dashboard.is_logged_in()