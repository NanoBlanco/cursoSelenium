from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_login_form():
    # --- ARRANGE: Preparar entorno ---
    options = Options()
    # options.add_argument("--headless")
    service = Service()  # usa el driver del sistema
    driver = webdriver.Chrome(service=service, options=options)
    driver.get("https://login-selenium.netlify.app/")
    driver.maximize_window()

    try:
        # --- ACT: Ejecutar acciones ---
        user_input = driver.find_element(By.ID, "user")
        pass_input = driver.find_element(By.ID, "pass")
        login_button = driver.find_element(By.ID, "login")

        user_input.send_keys("admin")
        pass_input.send_keys("123456")
        login_button.click()

        # --- ASSERT: Verificar resultado ---
        wait = WebDriverWait(driver, 10)
        alert = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "alert")))
        message = alert.text.strip()

        if message == "Formulario enviado. (En un caso real se haría POST al servidor)":
            print("✅ Prueba exitosa: mensaje correcto encontrado.")
        else:
            print(f"❌ Prueba fallida: mensaje inesperado -> '{message}'")

    except Exception as e:
        print(f"❌ Error durante la prueba: {e}")

    finally:
        driver.quit()


# Ejecutar la prueba
if __name__ == "__main__":
    test_login_form()
