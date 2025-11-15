from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait as wt
from selenium.webdriver.support import expected_conditions as Ec
import pytest
import time
from selenium.webdriver import ActionChains

@pytest.fixture()
def edge():
    driver=webdriver.Edge()
    driver.maximize_window()
    yield driver
"""
def test_until_load(edge):
    edge.get("https://www.admlucid.com/")
    time.sleep(3)
    img=edge.find_element(by=By.XPATH,value="/html/body/div[1]/main/div[1]/img")
    wait=wt(edge,timeout=18)
    wait.until(Ec.visibility_of(img))
    wait.until(Ec.title_is('Admlucid'))
    print(edge.title)

def test_2(edge):
    edge.get("https://www.admlucid.com/Home/WebElements")
    time.sleep(3)
    wait=wt(edge,timeout=10)
    checkbox3=edge.find_element(by=By.XPATH,value='/html/body/div[1]/main/table/tbody/tr[4]/td[9]/input')
    try:
        wait.until(Ec.element_to_be_selected(checkbox3))
        print("selected")
    except:
        print('Not selected')
    checkbox3.click()
    try:
        wait.until(Ec.element_to_be_selected(checkbox3))
        print("selected")
    except:
        print('Not selected')


def test_until_clickable(edge):
    edge.get("https://www.admlucid.com/Home/WebElements")
    time.sleep(3)
    wait=wt(edge,timeout=20)
    button=edge.find_element(by=By.ID,value="Wait45")
    footer=edge.find_element(by=By.TAG_NAME,value="footer")
    ActionChains(edge)\
        .scroll_to_element(footer)\
        .perform()
    time.sleep(2)
    button.click()
    try:
        wait.until(Ec.element_to_be_clickable(button))
        print("Clickable")
    except:
        print("Not clickable")
"""

def test_umtil_alert(edge):
    edge.get("https://www.admlucid.com/Home/WebElements")
    time.sleep(3)
    button=edge.find_element(by=By.ID,value="Button1")
    button.click()
    wait=wt(edge,timeout=5)
    try:
        wait.until(Ec.alert_is_present())
        print("alert")
    except:
        print("no alert")
    time.sleep(2)

def test_until_new_window(edge):
    edge.get("https://www.alberta.ca/about-the-alberta-public-service")
    time.sleep(3)
    edge.find_element(by=By.XPATH,value='//*[@id="main"]/div/div[2]/div[2]/div/div/p/a[2]').click()
    wait=wt(edge,timeout=10)
    try:
        wait.until(Ec.number_of_windows_to_be(2))
        print('2nd Window is Opened')
    except:
        print("No 2nd Window")
    time.sleep(2)