import time
from selenium import webdriver

username = "admin"
password = "admin"

def test_login():
    driver = webdriver.Chrome()
    driver.maximize_window()

    driver.get("https://admin:admin@the-internet.herokuapp.com/basic_auth")
    time.sleep(5)
