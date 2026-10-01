# from python_automation1.page_objects.base_page import BasePage
# from playwright.sync_api import expect
# from python_automation1.helper.utils import log_message, LogLevel, take_screenshot


# class AooValidation(BasePage):
#     def __init__(self, setup_all_pages):
#         self.login_page, self.main_page = setup_all_pages
#         super().__init__(self.login_page)


# def validate_user_logged_in(self):
#     login_button=self.login_page.login_button
#     try:
#         expect(login_button).not_to_be_visible(),"failed to login"
#     except Exception as e:
#         log_message(self.logger,"login failed",LogLevel.ERROR)
#         take_screenshot(self.page,"failed login")
#         raise Exception("login failed, the  login button stil appears") from e
    

# def validate_user_failed_login(self,expected_error_message):
#     login_button=self.login_page.login_button
#     get_error_message=self.login_page.get_error_message(expected_error_message)
    
#     try:
#         expect(login_button).to_be_visible(),"login button was expected to an hidden, but it was visible"
#         expect(get_error_message).to_be_visible(),"expected error message mismatch"
#     except Exception as e:
#         log_message(self.logger,"login button was expected to an hidden",LogLevel.ERROR)
#         take_screenshot(self.page,"login button was expected to an hidden, but it was visible")
#         raise Exception("login failed:login button did not disappear") from e

import pytest

from python_automation1.page_objects.base_page import BasePage
from playwright.sync_api import expect
from python_automation1.helper.utils import (
    log_message,
    LogLevel,
    take_screenshot)

class AooValidation(BasePage):

    def __init__(self, setup_all_pages):
        self.login_page, self.main_page = setup_all_pages
        print("login_page type =", type(self.login_page))
        print("login_page.page type =", type(self.login_page.page))

        super().__init__(self.login_page.page)

        print("self.page type =", type(self.page))

    def validate_user_logged_in(self):
        login_button = self.login_page.login_button

        try:
            expect(login_button).not_to_be_visible()
        except Exception as e:
            log_message(
                self.logger,
                "login failed",
                LogLevel.ERROR
            )
            take_screenshot(self.page, "failed_login")
            raise Exception(
                "login failed, login button still appears"
            ) from e

    # def validate_user_failed_login(self, expected_error_message):
        
    #     login_button = self.login_page.login_button
    #     error_message = self.login_page.get_error_message(
    #         expected_error_message
    #     )

    #     try:
    #         # Debugging
    #         # print("\nCurrent URL:", self.page.url)
    #         # print("\nPage Content:")
    #         # print(self.page.locator("body").text_content())
    #         log_message(
    #             self.logger,
    #             f"Current URL: {self.page.url}",
    #             LogLevel.INFO
    #         )
    #         print(f"\nCurrent URL: {self.page.url}")

    #         log_message(self.logger,f"Page Content: {self.page.locator('body').inner_text()}",LogLevel.INFO)
    #         expect(login_button).to_be_visible()
    #         expect(error_message).to_be_visible()

    #     except Exception as e:
    #         log_message(
    #             self.logger,
    #             "error validation failed",
    #             LogLevel.ERROR
    #         )

    #         take_screenshot(
    #             self.page,
    #             "failed_login_validation"
    #         )

    #         raise Exception(
    #             "login validation failed"
    #         ) from e
    def validate_user_failed_login(self, expected_error_message):
        print(f"\nCurrent URL: {self.page.url}")
        with open("debug.html", "w", encoding="utf-8") as f:
            f.write(self.page.content())

        if "two_step_verification" in self.page.url:
                pytest.skip(
                "Facebook redirected to two_step_verification flow,URL={self.page.url}"
                )
        login_button = self.login_page.login_button
        error_message = self.login_page.get_error_message(
            expected_error_message
        )

        try:
        #     log_message(
        #         self.logger,
        #         f"Current URL: {self.page.url}",
        #         LogLevel.INFO
        #     )   

        #     print(f"\nCurrent URL: {self.page.url}")
        #     print(f"\nPage Title: {self.page.title()}")

        #  # Save current page HTML for debugging
        #     with open("debug.html", "w", encoding="utf-8") as f:
        #         f.write(self.page.content())

        #     print(f"\nCurrent URL: {self.page.url}")
        #     print("\nLogin Button Count:", login_button.count())
        #     print("\nError Message Count:", error_message.count())
            expect(login_button).to_be_visible(timeout=10000)
            expect(error_message).to_be_visible(timeout=10000)

        except Exception as e:
            # log_message(
            #     self.logger,
            #     f"Validation failed. Current URL: {self.page.url}",
            #     LogLevel.ERROR
            # )

            take_screenshot(
                self.page,
                "failed_login_validation"
            )

            raise Exception(
                f"login validation failed. URL={self.page.url}"
            ) from e