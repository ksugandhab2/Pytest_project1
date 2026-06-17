# open browser and load the login page

from python_automation1.helper.config import VALID_CREDENTIALS
import pytest
# from python_automation1.helper.validation import AooValidation




def test_successfully_login(setup_load_page, validation):
    login_page=setup_load_page
    login_page.perform_login(VALID_CREDENTIALS["email"],VALID_CREDENTIALS["password"])
    validation.validate_user_logged_in()

@pytest.mark.parametrize(
    "username,password,error_message",
    [
        ("wrong username", f"{VALID_CREDENTIALS["password"]}", "The email address or mobile number you entered isn't connected to an account."),
        (f"{VALID_CREDENTIALS["email"]}", "wrong password", "The password you've entered is incorrect."),
        ("", f"{VALID_CREDENTIALS["password"]}", "The email address or mobile number you entered isn't connected to an account."),
        (f"{VALID_CREDENTIALS["email"]}","", "The password you've entered is incorrect")
    ]
)
def test_failed_login(
    setup_load_page,
    validation,
    username,
    password,
    error_message
):
    login_page = setup_load_page
    login_page.perform_login(username, password)
    validation.validate_user_failed_login(error_message)

# @pytest.mark.parametrize("username ,password, error_message",
#                          [
#                             ("wrong username", "valid password","isn't connected to an account."),
#                             ("valid username", "wrong password","isn't connected to an account."),
#                             ("missing username","valid password","isn't connected to an account."),
#                             ("valid username","missing password","isn't connected to an account.")
                             
#                          ])

# def test_failed_login(setup_load_page,validation,username,password):
#     login_page=setup_load_page
#     login_page.perform_login(username,password)
#     validation.validate_user_failed_login()
    # login_button=login_page.login_button
    # expect(login_button).to_be_visible(),"fail to login"
    # login_
    # expect(login_button).to
#username
#paswword 
#presss login
#verify logger in succesfullyS
##test2
#[wrong username, valid password]
#[valid username, wrong password]
#[missing username, valid password]
#[valid username,missing password]

#open browser and loaf the login page
#enter test case
#press login
#verify failed login
