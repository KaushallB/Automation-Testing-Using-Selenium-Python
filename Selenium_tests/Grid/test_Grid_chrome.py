import sys
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
"""
def test_1_pageTitleUrl():
    global driver
    rul="http://localhost:4444"
    try:
            driver=webdriver.Remote(
                  command_executor=rul,
                  options=webdriver.ChromeOptions()
            )
            time.sleep(2)
            driver.get("https://admlucid.com")
    except:
          print("coiuldnt start")
    try:
          assert driver.current_url=="https://admlucid.com"
    except Exception as e:
          print(f"Exception:{e}")
"""

def test_submit_form():
   
    global driver
    rul="http://localhost:4444"

    try:
            driver=webdriver.Remote(
                  command_executor=rul,
                  options=webdriver.ChromeOptions()
            )
            time.sleep(2)
            driver.get("https://admlucid.com/Home/WebElements")
    except:
          print("coudln't start")
    try:
       
        name = driver.find_element(By.NAME, "Name")
        name.clear()
        name.send_keys("Ram")
    except Exception:
        print("Couldn't find Name element")

    try:
        email = driver.find_element(By.NAME, "EMail")
        email.clear()
        email.send_keys("Ramu@gmail.com")
    except Exception:
        print("Couldn't find EMail element")

    try:
        phone = driver.find_element(By.NAME, "Telephone")
        phone.clear()
        phone.send_keys("988824324")
    except Exception:
        print("Couldn't find Telephone element")

    driver.execute_script("window.scrollTo(0, 300);")
    time.sleep(2)

    try:
        radio = driver.find_element(By.XPATH, "/html/body/div[1]/main/form/p[4]/input[1]")
        radio.click()
        if radio.is_selected():
            print("Radio button is selected")
    except Exception:
        print("Couldn't find Radio button")

    driver.execute_script("window.scrollTo(0, 300);")
    time.sleep(2)

    try:
        element1 = driver.find_element(By.NAME, "age")
        select = Select(element1)
        select.select_by_visible_text('11')
    except Exception:
        print("Couldn't find Age dropdown")

    driver.execute_script("window.scrollTo(0, 300);")
    time.sleep(2)

    try:
        element2 = driver.find_element(By.NAME, "Service")
        select = Select(element2)
        select.select_by_visible_text('Child Care')
    except Exception:
        print("Couldn't find Service dropdown")

    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    try:
        submit = driver.find_element(By.NAME, "Submit")
        submit.click()
        time.sleep(5)
        driver.switch_to.alert.accept()
    except Exception:
        print("Couldn't submit form or accept alert")

    finally:
        driver.quit()  # Always close browser at end
