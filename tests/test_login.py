
from pages.login_page import LoginPage
from utilities import read_excel
import pytest

@pytest.mark.parametrize("username,password", read_excel.get_data())
def test_valid_login(setup_and_teardown,username,password):
    lp=LoginPage(setup_and_teardown)
    lp.enter_username(username)
    lp.enter_password(password)
    lp.click_btn()
