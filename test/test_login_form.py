import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.mark.e2e
def test_login_form(driver):
    # --- ARRANGE: Preparar entorno ---
    driver.get("https://login-selenium.netlify.app/")

    # --- ACT: Ejecutar acciones ---
    driver.find_element(By.ID, "user").send_keys("admin")
    driver.find_element(By.ID, "pass").send_keys("123456")
    driver.find_element(By.ID, "login").click()

    # --- ASSERT: Verificar resultado ---
    wait = WebDriverWait(driver, 10)
    alert = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "alert")))
    message = alert.text.strip()

    assert message == "Formulario enviado. (En un caso real se haría POST al servidor)", f"❌ Mensaje inesperado: '{message}'"
