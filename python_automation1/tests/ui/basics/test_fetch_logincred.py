import time

from playwright.sync_api import Page , expect


def test_fecth_login_cred(page:Page):
    page.goto("https://www.saucedemo.com/")
    login_cred=page.locator("//div[@id='login_credentials']").inner_text()
    print(login_cred)
    # credentials=[]
    # credentials.append(login_cred)
    # print(credentials)
    usernames = [
    line.strip()
    for line in login_cred.splitlines()
    if line.strip() and line.strip() != "Accepted usernames are:"
    ]

    print(", ".join(usernames)) 

    for names in usernames:
        if names == "performance_glitch_user":
            page.locator("#user-name").fill(names)
            break

    page.locator("//input[@id='password']").fill("secret_sauce")

    page.locator("[data-test=\"login-button\"]").click()

    time.sleep(4)