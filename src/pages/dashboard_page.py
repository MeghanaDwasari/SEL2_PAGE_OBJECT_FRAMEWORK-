from selenium.webdriver.common.by import By
from src.pages.base_page import BasePage

class DashboardPage(BasePage):

    FLASH_MESSAGE = (By.ID, "flash")

    def is_logged_in(self):
        message = self.wait_for(self.FLASH_MESSAGE)
        return "You logged into a secure area!" in message.text

    def logout(self):
        logout_btn = (By.CSS_SELECTOR, "a.button.secondary.radius")
        self.click(logout_btn)