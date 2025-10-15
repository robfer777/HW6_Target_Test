from selenium.webdriver.common.by import By
from application.pages.base_page import BasePage

class MainPage(BasePage):
    CART_ICON = (By.CSS_SELECTOR, "a[data-test='@web/CartLink']")

    def open_main_page(self):
        self.open_url("https://www.target.com/")

    def click_cart_icon(self):
        self.click(self.CART_ICON)
