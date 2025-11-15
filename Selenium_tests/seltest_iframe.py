from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options as ChromeOptions
import time
import pytest

@pytest.fixture
def brave():
    brave_options = ChromeOptions()
    brave_options.binary_location = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
    driver = webdriver.Chrome(options=brave_options)
    driver.maximize_window()
    yield driver
    driver.quit()

def test_1(brave):
    brave.get("http://localhost:3000/login")
    time.sleep(2)

   
    button = brave.find_element(By.XPATH, '//*[@id="google-button"]/div/div/div/div[2]/span[1]')
    button.click()
    time.sleep(2)

    # Saving current window handle
    original_window = brave.current_window_handle

    
    time.sleep(2)

    # Switching to new window
    all_windows = brave.window_handles
    for handle in all_windows:
        if handle != original_window:
            brave.switch_to.window(handle)
            break
    
    print("Switched to Google Sign-In window.")

    email_field=brave.find_element(by=By.NAME,value='identifier')
    email_field.clear()
    email_field.send_keys('021bim013@sxc.edu.np')

    next_btn=brave.find_element(by=By.XPATH,value='//*[@id="identifierNext"]/div/button/span')
    next_btn.click()
    time.sleep(3)

    pw_field=brave.find_element(by=By.CSS_SELECTOR,value='#password > div.aCsJod.oJeWuf > div > div.Xb9hP > input')
    pw_field.clear()
    pw_field.send_keys('Sefutbol@11s')
    next=brave.find_element(by=By.XPATH,value='//*[@id="passwordNext"]/div/button/span')
    next.click()
    time.sleep(3)

    con=brave.find_element(by=By.XPATH,value='//*[@id="yDmH0d"]/c-wiz/div/div[3]/div/div/div[2]/div/div/button/span')
    con.click()
    time.sleep(10)