from selenium import webdriver
from selenium.webdriver.common.actions.wheel_input import ScrollOrigin
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import json
import pytest

@pytest.fixture
def chrome():
    options=webdriver.ChromeOptions()

    #Geolocation

    options.add_experimental_option('excludeSwitches',['enable-logging'])
    options.add_argument('--auto-open-devtools-for-tabs')
    options.add_experimental_option('prefs',{
        "profile.default_content_setting_values.geolocation":1
    })

    #performanceMetric
    
    options.add_argument('--headless') #to run in headless mode
    options.add_argument('--disable-gpu')
    options.add_argument('----no-sandbox')
    options.add_argument('--enable-logging')
    options.add_argument('--v=1')
    
    service=Service(ChromeDriverManager().install())
    driver=webdriver.Chrome(service=service,options=options)
    driver.maximize_window()
    yield driver
"""
@pytest.mark.parametrize("city",["Kathmandu","Nagarkot"])
def test_geo(chrome,city):
    global latitude,longtitude

    match city:
        case 'Kathmandu':
            latitude=27.70169000
            longtitude=85.32060000
        case 'nagarkot':
            latitude=27.71522000	
            longtitude=85.52075000
    accuracy=100

    try:
        chrome.get("https://my-location.org/")
        time.sleep(2)

        params={
            'latitude':latitude,
            'longtitude':longtitude,
            'accuracy':accuracy
        }

        chrome.execute_cdp_cmd("Page.setGeolocationOverride",params)
        chrome.refresh()
        
        time.sleep(3)

        lat_element=chrome.find_element(By.ID,'latitude')
        lon_element=chrome.find_element(By.ID,'longtitude')

        print(f"Latitude displayed:{lat_element.text}")
        print(f"Latitude displayed:{lon_element.text}")

    finally:
        chrome.quit()


def test_performance(chrome):
    try:
        chrome.execute_cdp_cmd('Performance.enable',{})

        chrome.get("https://www.admlucid.com/")

        time.sleep(2)

        metrics=chrome.execute_cdp_cmd('Performance.getMetrics',{})
        print(json.dumps(metrics,indent=2))

        #timeline

        # entries=chrome.execute_cdp_cmd('Performance.getTimeline',{})
        #print(json.dumps(entries,indent=2))

    finally:
        chrome.execute_cdp_cmd('Performance.disable',{})
        chrome.quit()
"""

def test_device(chrome):
    try:
        device_metrics = {
            "width": 375,
            "height": 812,
            "deviceScaleFactor": 3,
            "mobile": True,
            "screenOrientation": {
                "type": "portraitPrimary",
                "angle": 0
            }
        }

        chrome.execute_cdp_cmd("Emulation.setDeviceMetricsOverride", device_metrics)

        chrome.get("https://www.admlucid.com/")

        time.sleep(5)

        print(chrome.title)

    finally:
        chrome.quit()
