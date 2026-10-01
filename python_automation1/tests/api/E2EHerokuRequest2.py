from playwright.sync_api import Page, expect, Playwright
import json

def test_PostData(playwright: Playwright):
    request=playwright.request.new_context()
    fileInput = open("/Users/lucky/PycharmProjects/PlaywrightPython/APIs/postdata.json", "r")
    inputData = json.load(fileInput)
    response = request.post("https://restful-booker.herokuapp.com/booking", data=inputData)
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
    request.dispose()

def test_getData(playwright: Playwright):
    request=playwright.request.new_context()
    fileInput = open("/Users/lucky/PycharmProjects/PlaywrightPython/APIs/postdata.json", "r")
    outputData = json.load(fileInput)
    response = request.get(f"https://restful-booker.herokuapp.com/booking/{booking_id}")
    print(response.status)
    responseBody = response.json() # convert --> print the response body
    print(responseBody)
    assert responseBody ==outputData
    request.dispose()

def test_accessToken(playwright: Playwright):
    request=playwright.request.new_context()
    fileInput = open("/Users/lucky/PycharmProjects/PlaywrightPython/APIs/auth.json", "r")
    inputData = json.load(fileInput)
    response = request.post("https://restful-booker.herokuapp.com/auth", data=inputData)
    print(response.status)
    responseBody = response.json() # convert --> print the response body
    print(responseBody)
    assert response.status == 200
    assert "token" in responseBody
    global token
    token = responseBody["token"]
    print(token)

    request.dispose()

def test_partialUpdateBooking(playwright: Playwright):
    request = playwright.request.new_context()
    fileInput = open("/Users/lucky/PycharmProjects/PlaywrightPython/APIs/partialupdatepostdata.json", "r")
    inputData = json.load(fileInput)
    headers = {"Cookie": f"token={token}"}
    response = request.patch(f"https://restful-booker.herokuapp.com/booking/{booking_id}", data=inputData, headers=headers)
    reponseBody = response.json()
    print(response.status)
    print(reponseBody)
    request.dispose()

def test_updateBooking(playwright: Playwright):
    request = playwright.request.new_context()
    fileInput = open("/Users/lucky/PycharmProjects/PlaywrightPython/APIs/updatepostdata.json", "r")
    inputData = json.load(fileInput)
    headers = {"Cookie": f"token={token}"}
    response = request.put(f"https://restful-booker.herokuapp.com/booking/{booking_id}",data=inputData, headers=headers)
    reponseBody = response.json()
    print(response.status)
    print(reponseBody)
    request.dispose()

def test_deleteBooking(playwright: Playwright):
    request = playwright.request.new_context()
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Cookie": f"token={token}"
        }
    response = request.delete("https://restful-booker.herokuapp.com/booking/3773", headers=headers)
    print(response.status)
    request.dispose()
