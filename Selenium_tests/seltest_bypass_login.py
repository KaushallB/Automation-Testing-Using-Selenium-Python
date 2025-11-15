import time
import base64
from selenium import webdriver
from src.pages.loginpage import Loginpage

def test_login():
    try:
        driver = webdriver.Chrome()
        driver.maximize_window()
        driver.execute_cdp_cmd('Network.enable', {})

        auth = {
            'email': 'admin@mail.com',
            'password': 'admin'
        }

        credentials = f"{auth['email']}:{auth['password']}"
        encoded_credentials = base64.b64encode(credentials.encode()).decode()

        driver.execute_cdp_cmd('Network.setExtraHTTPHeaders', {
            'headers': {
                'Authorization': 'Basic ' + encoded_credentials
            }
        })

        driver.get("http://localhost:3000")
        time.sleep(2)

    except Exception as e:
        driver.save_screenshot("Login_Error.png")
        print(f"Test Login failed: {e}")
        raise

    finally:
        driver.quit()
