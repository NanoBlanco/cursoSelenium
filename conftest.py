import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    """Inicializa y finaliza el navegador Chrome."""
    options = Options()
    options.add_argument("--headless")  # opcional
    service = Service()  # ChromeDriver del PATH
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    yield driver
    driver.quit()
