from behave import given, when, then
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from pages.form_page import FormPage
import requests
import json

driver = None
form_page = None
api_response = None

@given('I am on the demo form page')
def step_open_form(context):
    global driver, form_page
    driver = webdriver.Chrome(ChromeDriverManager().install())
    form_page = FormPage(driver)
    form_page.load()

@when('I submit the form with name "{name}" and email "{email}"')
def step_submit_form(context, name, email):
    global api_response
    form_page.fill_form(name, email)
    # httpbin returns JSON on POST
    import time
    time.sleep(2)
    page_source = driver.page_source
    try:
        json_start = page_source.find('{')
        json_str = page_source[json_start:]
        api_response = json.loads(json_str)
    except:
        api_response = {}

@then('the API response should contain name "{expected_name}" and email "{expected_email}"')
def step_verify_api_response(context, expected_name, expected_email):
    assert api_response is not None
    form_data = api_response.get("form", {})
    assert form_data.get("custname") == expected_name
    assert form_data.get("custemail") == expected_email
    driver.quit()