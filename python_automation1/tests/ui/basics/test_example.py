from playwright.sync_api import Page,expect


def test_has_title(page:Page):
    page.goto("https://playwright.dev/python/")

    expect(page).to_have_title("Fast and reliable end-to-end testing for modern web apps | Playwright Python ")
    print("title succesfully validate",page.title())

def test_get_started_link(page:Page):
    page.goto("https://playwright.dev/python/")  

    page.get_by_role("link",name="Get started").click()
