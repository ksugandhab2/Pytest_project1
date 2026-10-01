from playwright.sync_api import Playwright



def test_example(playwright:Playwright):
    request=playwright.request.new_context()

    response=request.get("https://api.restful-api.dev/objects")

    print(response.status)
    print(response.json())


def test_GetAPI2(playwright:Playwright):
    request= playwright.request.new_context()
    response=request.get("https://api.restful-api.dev/objects/7")

    print(response.status)
    responseBody=response.json()
    # dataOptions=responseBody["data"]
    # print(dataOptions["price"])
    # print(responseBody["data"]["price"])
    assert "name" in responseBody
    assert "id" in responseBody
    assert responseBody["id"]== '7'
    assert responseBody ["data"]["year"]==2019
    assert responseBody["data"]["price"]==1849.99

    request.dispose()