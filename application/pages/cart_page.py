from selenium.webdriver.common.by import By
from application.pages.base_page import BasePage

class CartPage(BasePage):
    EMPTY_CART_MESSAGE = (
        By.XPATH,
        "//h1[contains(text(),'Your cart is empty')] | "
        "//div[contains(text(),'Your cart is empty')] | "
        "//span[contains(text(),'Your cart is empty')] | "
        "//*[contains(text(),'empty')]"
    )

    def verify_cart_empty_message(self):
        try:
            self.verify_text("Your cart is empty", self.EMPTY_CART_MESSAGE)
        except Exception as e:
            print("\n--- DEBUG INFO ---")
            print("Page title:", self.driver.title)
            print("Current URL:", self.driver.current_url)
            print("Page source snippet:\n", self.driver.page_source[:1000])
            print("--- END DEBUG INFO ---\n")
            raise e
