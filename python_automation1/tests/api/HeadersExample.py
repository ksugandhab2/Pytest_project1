import pytest
from playwright.sync_api import Page, expect, Playwright
import json

base_url = "https://restful-booker.herokuapp.com"

def read_json_file(file_path):
    fileInput = open(file_path, "r")
    inputData = json.load(fileInput)
    return inputData


@pytest.fixture(scope="session")
def request_context(playwright: Playwright):
    request = playwright.request.new_context()
    yield request
    request.dispose()


def test_PostData(request_context):
    inputData = read_json_file("/Users/sugandhak/Documents/PythonProjects/Python/Automation /Pytest_project1/python_automation1/helper/postdata.json")
    response = request_context.post(f"{base_url}/booking", data=inputData)
    responseBody = response.json() # convert --> print the response body
    responseHeaders = response.headers
    print(responseHeaders)
    # print(response.headers["content-type"])
    assert "etag" in response.headers



