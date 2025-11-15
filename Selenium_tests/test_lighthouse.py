from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import time
import json
import pytest
import os

def test_1():
    chrome_options=Options()
    chrome_options.add_argument('--remote-debugging-port=9222')
    

    driver=webdriver.Chrome(options=chrome_options)
    url="https://admlucid.com"
    driver.get(url)
    time.sleep(5)

    command='lighthouse   "+url" --port=9222 --output=html --ouptut-path=../data/lighthouse.html'

    os.system(command)

    driver.quit()
