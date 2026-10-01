import json

from playwright.sync_api import Playwright


def test_get_Api2(playwright:Playwright):
    request=playwright.request.new_context()

    fileInput = open("/Users/sugandhak/Documents/PythonProjects/Python/Automation /Pytest_project1/python_automation1/helper/inputFile.json","r")
    outputData= json.load(fileInput)

    response= request.get("https://restful-booker.herokuapp.com/booking/1")
    print(response.status)
    responseBody = response.json()
    print(responseBody)

    assert responseBody == outputData

    request.dispose()

    
