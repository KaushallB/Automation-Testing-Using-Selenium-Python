from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.action_chains import ActionChains
#from selenium.webdriver.edge.service import Service as EdgeService
#from webdriver_manager.microsoft import EdgeChromiumDriverManager
import time

import pytest

@pytest.fixture
def edge():
    #service = EdgeService(EdgeChromiumDriverManager().install())
    #driver = webdriver.Edge(service=service)
    driver=webdriver.Edge()
    driver.maximize_window()
    yield driver
    #driver.quit()

def test_button(edge):

    try:
        edge.get("https://admlucid.com/Home/WebElements")
        #edge.implicitly_wait(10)

        title=edge.title

        assert title=="- Admlucid"


        button=edge.find_element(By.ID,value="/html/body/div[1]/main/table/tbody/tr[4]/td[2]/input")

        button.click()
        time.sleep(5)


    except Exception as e:
        edge.save_screenshot('test_button.png')
        print(f"Test Failed:{e}")
        raise
'''
'''
def test_button_afervalidation(edge):
    try:
        edge.get("https://admlucid.com/Home/WebElements")
        B1=edge.find_element(by=By.ID,value="Button1")

        if "button1" in B1.get_attribute(name="value"):
            print(B1.is_enabled())
            B1.click()
            edge.switch_to.alert.accept()
            print(B1.is_displayed())
            time.sleep(5)
    except Exception as e:
        edge.save_screenshot('buttonvalidationtext.png')
        print(f"Test failed:{e}")
        raise

def test_status(edge):
    try:
        edge.get("https://admlucid.com/Home/WebElements")
        b2=edge.find_element(by=By.NAME,value="Button2")
        print("Button2 is enabled")
        print(b2.is_enabled())
        print('Button2 is displayed')
        print(b2.is_displayed())

    except Exception as e:
        edge.save_screenshot('status.png')
        print(f"Test failed:{e}")
        raise

def test_textbox(edge):
    try:
        edge.get("https://admlucid.com/Home/WebElements")
        t1=edge.find_element(by=By.ID,value="Text1")
        t1.clear()
        t1.send_keys("Hello My name is Abcde")
        time.sleep(5)

        b1=edge.find_element(by=By.ID,value="Submit1")
        b1.click()

    except Exception as e:
        edge.save_screenshot('textbox.png')
        print(f"Test failed:{e}")
        raise
     
def test_fileupload(edge):
    try:
        edge.get("https://admlucid.com/Home/WebElements")
        f1=edge.find_element(by=By.ID,value='File1')
        f2=edge.find_element(by=By.NAME,value='File2')
        f1.send_keys("C:\\Users\\Acer\\Desktop\\intern-stock-market-qa\\Selenium\\test_1_failure.png")
        f2.send_keys("C:\\Users\\Acer\\Desktop\\intern-stock-market-qa\\Selenium\\test_2_failure.png")
        time.sleep(5)
    except Exception as e:
        edge.save_screenshot('fileupload.png')
        print(f"Test failed:{e}")
        raise
"""
def test_text_area(edge):
    try:
        edge.get("https://admlucid.com/Home/WebElements")
        t1=edge.find_element(by=By.CSS_SELECTOR,value="#TextArea1") #copied by clicking copy as selector
        t1.clear()
        s=input("Enter text:") #run using pytest filename.py -s
        t1.send_keys(s)
        time.sleep(5)

    except Exception as e:
        edge.save_screenshot('textarea.png')
        print(f"Test failed:{e}")
        raise

def test_checkbox(edge):
    try:
        edge.get("https://admlucid.com/Home/WebElements")
        c1=edge.find_element(by=By.XPATH,value='//*[@id="Checkbox1"]')
        c1.click()
        if(c1.is_selected()):
            print("It is selected") 
    
    except Exception as e:
        edge.save_screenshot('checkbox.png')
        print(f"Test failed:{e}")
        raise

def test_radio(edge):
     try:
        edge.get("https://admlucid.com/Home/WebElements")
        r1=edge.find_element(by=By.ID,value='Radio1')
        r1.click()
        if(r1.is_selected()):
            print("It is selected") 
    
     except Exception as e:
        edge.save_screenshot('checkbox.png')
        print(f"Test failed:{e}")
        raise

'''