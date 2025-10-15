import sys
import os
import time
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from application.pages.main_page import MainPage
from application.pages.cart_page import CartPage
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def test_cart_empty():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()

    main_page = MainPage(driver)
    cart_page = CartPage(driver)

    main_page.open_main_page()
    time.sleep(3)
    main_page.click_cart_icon()
    cart_page.verify_cart_empty_message()

    driver.quit()
