from selenium import webdriver
from selenium.webdriver.common.by import By


def test_login_valid_user():
    # Preparar entorno
    driver = webdriver.Chrome()
    driver.get("https://example.com/login")

    # Ejecutar acción
    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("1234")
    driver.find_element(By.ID, "login-button").click()

    # Verificar resultado esperado
    success_msg = driver.find_element(By.ID, "welcome-msg").text
    assert success_msg == "Bienvenido, admin"

    driver.quit()
