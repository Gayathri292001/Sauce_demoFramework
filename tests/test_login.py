
from Sauce_demo_Framework.pages.login_page import LoginPage
from Sauce_demo_Framework.utilities import read_excel
import pytest

@pytest.mark.parametrize("username,password", read_excel.get_data())
def test_valid_login(setup_and_teardown,username,password):
    lp=LoginPage(setup_and_teardown)
    lp.enter_username(username)
    lp.enter_password(password)
    lp.click_btn()
