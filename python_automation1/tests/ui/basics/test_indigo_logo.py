from os import path

from playwright.sync_api import Page , expect


def test_indigo_logo(page:Page):

    page.goto("https://www.goindigo.in/")

    # page.locator('img[src*="skai-launcher-logo"]').screenshot(path="logo.png")
    # page.locator("img").first.screenshot(path="logo.png")

   

    logo = page.locator('img[src*="skai-launcher-logo"]')
    logo.wait_for(state="visible")

    page.wait_for_function("""
        img => img.complete && img.naturalWidth > 0
    """, arg=logo.element_handle())

    logo.screenshot(path="logo.png")