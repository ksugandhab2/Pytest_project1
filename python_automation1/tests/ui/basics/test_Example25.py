import re
import time

from playwright.sync_api import Page, expect

def test_HandleDropDown(page: Page):
    page.goto("https://testpages.herokuapp.com/pages/forms/html-form/")
    time.sleep(1)
    # page.get_by_role("listbox").select_option(["Selection Item 1", "Selection Item 3"])
    # multiSelectOptions = page.get_by_role("listbox").get_by_role("option").all_text_contents()
    multiSelectOptions = page.get_by_role("listbox").get_by_role("option")
    for i in range(multiSelectOptions.count()):
        # print(multiSelectOptions.nth(i).text_content())
        print(multiSelectOptions.nth(i).inner_text())


    # multiSelectOptions = page.get_by_role("listbox").get_by_role("option").all_inner_texts()
    # for option in multiSelectOptions:
    #     print(option)

    #inner_text: will return without space or text_content: will return with space

















