from jsonschema import validate
from playwright.sync_api import Page, expect, Playwright
import json

def test_PostData(playwright: Playwright):
    request=playwright.request.new_context()
    fileInput = open("//Users/sugandhak/Documents/PythonProjects/Python/Automation /Pytest_project1/python_automation1/helper/postdata.json", "r")
    inputData = json.load(fileInput)
    response = request.post("https://restful-booker.herokuapp.com/booking", data=inputData)
    responseBody = response.json() # convert --> print the response body
    inputSchema = {
    "$schema": "http://json-schema.org/draft-06/schema#",
    "$ref": "#/definitions/Welcome6",
    "definitions": {
        "Welcome6": {
            "type": "object",
            "additionalProperties": False,
            "properties": {
                "bookingid": {
                    "type": "integer"
                },
                "booking": {
                    "$ref": "#/definitions/Booking"
                }
            },
            "required": [
                "booking",
                "bookingid"
            ],
            "title": "Welcome6"
        },
        "Booking": {
            "type": "object",
            "additionalProperties": False,
            "properties": {
                "firstname": {
                    "type": "string"
                },
                "lastname": {
                    "type": "string"
                },
                "totalprice": {
                    "type": "integer"
                },
                "depositpaid": {
                    "type": "boolean"
                },
                "bookingdates": {
                    "$ref": "#/definitions/Bookingdates"
                },
                "additionalneeds": {
                    "type": "string"
                }
            },
            "required": [
                "additionalneeds",
                "bookingdates",
                "depositpaid",
                "firstname",
                "lastname",
                "totalprice"
            ],
            "title": "Booking"
        },
        "Bookingdates": {
            "type": "object",
            "additionalProperties": False,
            "properties": {
                "checkin": {
                    "type": "string",
                    "format": "date"
                },
                "checkout": {
                    "type": "string",
                    "format": "date"
                }
            },
            "required": [
                "checkin",
                "checkout"
            ],
            "title": "Bookingdates"
        }
    }
}


    validate(instance=responseBody, schema=inputSchema)




