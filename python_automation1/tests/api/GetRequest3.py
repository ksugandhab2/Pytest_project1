import base64

from playwright.sync_api import Page, expect, Playwright


def test_example(playwright: Playwright):
    request=playwright.request.new_context()
    credentials = base64.b64encode(b"path:path").decode("utf-8")

    response = request.get("https://httpbin.org/basic-auth/path/path",
                           headers={"Authorization": f"Basic {credentials}"})
    print(response.status)
    responseBody = response.json() # convert --> print the response body
    print(responseBody)




