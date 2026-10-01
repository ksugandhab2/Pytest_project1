import pytest
from playwright.sync_api import Page, expect, Playwright
import json


@pytest.fixture(scope="session")
def request_context(playwright: Playwright):
    request = playwright.request.new_context()
    yield request
    request.dispose()


def test_PostData(request_context):

    fileInput = open("/Users/lucky/PycharmProjects/PlaywrightPython/APIs/postdata.json", "r")
    inputData = json.load(fileInput)
    response = request_context.post("https://restful-booker.herokuapp.com/booking", data=inputData)
    responseBody = response.json() # convert --> print the response body
    print(responseBody)
    # assert responseBody == inputData
    assert "bookingid" in responseBody
    assert responseBody["booking"]["firstname"] == inputData["firstname"]
    assert responseBody["booking"]["lastname"] == inputData["lastname"]
    assert responseBody["booking"]["totalprice"] == inputData["totalprice"]
    assert responseBody["booking"]["depositpaid"] == inputData["depositpaid"]
    assert responseBody["booking"]["bookingdates"]["checkin"] == inputData["bookingdates"]["checkin"]
    assert responseBody["booking"]["bookingdates"]["checkout"] == inputData["bookingdates"]["checkout"]
    assert responseBody["booking"]["additionalneeds"] == inputData["additionalneeds"]
    global booking_id
    booking_id = responseBody["bookingid"]


def test_getData(request_context):

    fileInput = open("/Users/lucky/PycharmProjects/PlaywrightPython/APIs/postdata.json", "r")
    outputData = json.load(fileInput)
    response = request_context.get(f"https://restful-booker.herokuapp.com/booking/{booking_id}")
    print(response.status)
    responseBody = response.json() # convert --> print the response body
    print(responseBody)
    assert responseBody ==outputData


def test_accessToken(request_context):

    fileInput = open("/Users/lucky/PycharmProjects/PlaywrightPython/APIs/auth.json", "r")
    inputData = json.load(fileInput)
    response = request_context.post("https://restful-booker.herokuapp.com/auth", data=inputData)
    print(response.status)
    responseBody = response.json() # convert --> print the response body
    print(responseBody)
    assert response.status == 200
    assert "token" in responseBody
    global token
    token = responseBody["token"]
    print(token)


def test_partialUpdateBooking(request_context):

    fileInput = open("/Users/lucky/PycharmProjects/PlaywrightPython/APIs/partialupdatepostdata.json", "r")
    inputData = json.load(fileInput)
    headers = {"Cookie": f"token={token}"}
    response = request_context.patch(f"https://restful-booker.herokuapp.com/booking/{booking_id}", data=inputData, headers=headers)
    reponseBody = response.json()
    print(response.status)
    print(reponseBody)


def test_updateBooking(request_context):

    fileInput = open("/Users/lucky/PycharmProjects/PlaywrightPython/APIs/updatepostdata.json", "r")
    inputData = json.load(fileInput)
    headers = {"Cookie": f"token={token}"}
    response = request_context.put(f"https://restful-booker.herokuapp.com/booking/{booking_id}",data=inputData, headers=headers)
    reponseBody = response.json()
    print(response.status)
    print(reponseBody)


def test_deleteBooking(request_context: Playwright):

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Cookie": f"token={token}"
        }
    response = request_context.delete("https://restful-booker.herokuapp.com/booking/3773", headers=headers)
    print(response.status)

