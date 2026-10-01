from playwright.sync_api import Playwright
import json

def test_postApi(playwright:Playwright):
    request=playwright.request.new_context()
    fileInput=open("/Users/sugandhak/Documents/PythonProjects/Python/Automation /Pytest_project1/python_automation1/helper/postdata.json","r")
    inputData=json.load(fileInput)
    response=request.post("https://restful-booker.herokuapp.com/booking",data=inputData)
    print(response.status)
    responseBody=response.json()
    print(responseBody)

    request.dispose()