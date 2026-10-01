import time

from playwright.sync_api import Page,expect

def test_handledropdown(page:Page):
    page.goto("https://www.salesforce.com/form/developer-signup/?d=pb")
    time.sleep(3)

    dropdown=page.get_by_role("combobox",name="country/region").get_by_role("option").all_text_contents()
    print(len(dropdown))
    for option in dropdown:
        print(option)
    
    time.sleep(1)
    selectedoption=page.get_by_label("Country/region").select_option("BH")
    print("selected option got clicked",selectedoption)
    time.sleep(3)
