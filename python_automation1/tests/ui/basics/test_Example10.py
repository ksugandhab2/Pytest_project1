import time

from playwright.sync_api import Page, expect

# Id = “searchBox” , #id —> css for that element
# class= “classname” , .classname —> for that element
# placeholder= “enter name” , [placeholder=‘value’]
# .classname[attribute=‘value’]

def test_cssExample(page: Page) -> None:
    page.goto("https://www.saucedemo.com/")
    # ID --> how to convert into cssSelector
    # page.locator("#user-name").fill("srendra")
    # page.locator("css=input#user-name").fill("srendra")
    # page.locator(".submit-button btn_action").click()
    # page.locator("[data-test=\"password\"]").fill("secret_sauce")
    page.locator(".submit-button[data-test='login-button']").click()
    time.sleep(3)



    # page.locator(("input#password"))






