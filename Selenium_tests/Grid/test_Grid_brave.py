import sys
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities

def test_1_pageTitleUrl():
    global driver
    rul="http://localhost:4444/wd/hub"
    try:
            options=webdriver.ChromeOptions()
            options.binary_location = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
            driver=webdriver.Remote(
                  command_executor=rul,
                  options=options
            )
            time.sleep(2)
            driver.get("https://admlucid.com")
    except:
          print("coiuldnt start")
    try:
          assert driver.current_url=="https://admlucid.com"
    except Exception as e:
          print(f"Exception:{e}")

