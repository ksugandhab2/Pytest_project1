#perform_login
#login
#username
#password
#submit button
 #return mainpage

#fail -log +screenshot
#faul test 

from playwright.sync_api import Page 

from python_automation1.page_objects.base_page import BasePage
from python_automation1.helper.utils import log_message,LogLevel,take_screenshot
from python_automation1.page_objects.main_page import MainPage

class LoginPage(BasePage):
    def __init__(self, page:Page):
        super().__init__(page)
        self.username_field=self.page.get_by_role("textbox", name="Email address or mobile number")
        self.password_field=self.page.get_by_role("textbox", name="Password")
        self.login_button=self.page.get_by_role("button",name='Log In')
        # self.error_message=self.page.get_by_text("The email address or mobile number you entered isn't connected to an account.")

        # def get_error_message(self,expected_error_message):
        #     return self.error_message.locator(f"//div[contains(text(),'{expected_error_message}')]")
    def get_error_message(self, expected_error_message):
        # return self.page.get_by_text(expected_error_message)
        return self.page.get_by_text(
        expected_error_message,
        exact=False
    )
    
    def perform_login(self,username:str,password:str):
        log_message(self.logger,"Performing login",level=LogLevel.INFO)
        self.type_text(self.username_field,username)
        self.type_text(self.password_field,password)
        self.click_element(self.login_button)
        
        # if username field is still visible after submit, assume login failed
        # try:
        self.page.wait_for_load_state("networkidle")
        print(f"\nURL after login: {self.page.url}")
        if self.login_button.is_visible():
            # log_message(self.logger, "login failed", level=LogLevel.ERROR)
            log_message(
                self.logger,
                "Login attempt completed, validating error message",
                LogLevel.INFO
            )
            take_screenshot(self.page, "login failed")
            return None
        
        return MainPage(self.page)
            
        # except Exception:
            # if checking visibility errors, proceed to assume success
            # pass
        # store selector alternatives and resolve them lazily (page may not be navigated yet)
    #     self.username_selectors = [
    #         "#email",
    #         "input[name='email']",
    #         "input[id='email']",
    #         "input[placeholder='Email or phone number']",
    #         "input[placeholder='Email address or mobile number']",
    #     ]
    #     self.password_selectors = [
    #         "#pass",
    #         "input[name='pass']",
    #         "input[placeholder='Password']",
    #     ]
    #     self.login_button_selectors = [
    #         "[name='login']",
    #         "button[name='login']",
    #         "button[type='submit']",
    #         "text=Log In",
    #         "text=Log in",
    #     ]

    # def perform_login(self, username:str,password:str):
    #     log_message(self.logger,"performing login", level=LogLevel.INFO)
    #     username_loc = self.find_locator(*self.username_selectors, timeout=10000)
    #     password_loc = self.find_locator(*self.password_selectors, timeout=10000)

    #     self.type_text(username_loc, username)
    #     self.type_text(password_loc, password)

    #     # submit by pressing Enter on the password field (more resilient across UIs)
    #     self.press_key(password_loc, "Enter")

    #     # if username field is still visible after submit, assume login failed
    #     try:
    #         if username_loc.is_visible(timeout=3000):
    #             log_message(self.logger, "login failed", level=LogLevel.ERROR)
    #             take_screenshot(self.page, "login failed")
    #             return None
    #     except Exception:
    #         # if checking visibility errors, proceed to assume success
    #         pass

        
    

    
        
     