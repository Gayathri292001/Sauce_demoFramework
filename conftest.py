from selenium.webdriver import Edge,EdgeOptions
from time import sleep
import pytest
O=EdgeOptions()
O.add_experimental_option("detach",True)# To hold the browser

@pytest.fixture
def setup_and_teardown():
    driver = Edge(O)
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    sleep(2)
    yield driver
    driver.quit()





