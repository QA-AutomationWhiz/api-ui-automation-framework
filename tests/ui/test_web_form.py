import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.core.os_manager import ChromeType
from pages.form_page import FormPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os


@pytest.fixture
def driver():
    # Download and get correct .exe path
    driver_path = ChromeDriverManager(chrome_type=ChromeType.GOOGLE).install()
    driver_dir = os.path.dirname(driver_path)
    chromedriver_exe = os.path.join(driver_dir, "chromedriver.exe")

    if not os.path.isfile(chromedriver_exe):
        raise FileNotFoundError(f"chromedriver.exe not found! Got: {driver_path}")

    service = Service(chromedriver_exe)
    options = webdriver.ChromeOptions()
    # Keep visible for debugging
    # options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.mark.ui
def test_form_submission(driver):
    page = FormPage(driver)
    page.load()
    page.fill_form("John Doe", "john@example.com")

    WebDriverWait(driver, 10).until(
        EC.url_contains("/post")
    )
    assert "httpbin.org/post" in driver.current_url