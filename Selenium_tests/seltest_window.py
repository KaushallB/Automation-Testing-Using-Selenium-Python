from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.print_page_options import PrintOptions
import time
import pytest


@pytest.fixture()
def chrome():
    options=webdriver.ChromeOptions()
    options.add_experimental_option(name="excludeSwitches",value=['enable-logging'])
    driver=webdriver.Chrome(options)

    yield driver
    driver.fullscreen_window()
    driver.quit()
"""
def test1(chrome):
    chrome.get('https://admlucid.com/')
    width=chrome.get_window_size().get('width')
    height=chrome.get_window_size().get('height')
    print(f"width:{width}")
    print(f"height:{height}")


def test2(chrome):
    chrome.get('https://admlucid.com/')
    size=chrome.get_window_size()
    width=size.get('width')
    height=size.get('height')
    print(f"width:{width}")
    print(f"height:{height}")

def test3(chrome):
    chrome.get('https://admlucid.com/')
    chrome.set_window_size(1950,560)
    time.sleep(5)
    size=chrome.get_window_size()
    width=size.get('width')
    height=size.get('height')
    print(f"width:{width}")
    print(f"height:{height}")


def test4(chrome):
    chrome.get('https://admlucid.com/')
    time.sleep(5)
    position=chrome.get_windor_position()
    x=position.get('x')
    y=position.get('y')
    print(f"X-position:{x}")
    print(f"Y-position:{y}")


def test5(chrome):
    chrome.get('https://admlucid.com/')
    
    chrome.set_window_position(800,400)
    time.sleep(2)
    position=chrome.get_window_position()
    x=position.get('x')
    y=position.get('y')
    print(f"X-position:{x}")
    print(f"Y-position:{y}")


def test6(chrome):
    chrome.get('https://admlucid.com/')
    time.sleep(2)
    chrome.maximize_window()
    time.sleep(1)
    chrome.minimize_window()
    time.sleep(1)
    chrome.fullscreen_window()
    time.sleep(1)


def test_element_ss(chrome):
    chrome.get('https://admlucid.com/')
    time.sleep(2)
    ele=chrome.find_element(by=By.XPATH,value="/html/body/div[1]/main/div[1]/img")
    ele.screenshot('img-ss.png')
"""

def test_header(chrome):
    chrome.get('https://admlucid.com/Home/WebElements')
    time.sleep(2)
    header=chrome.find_element(By.CSS_SELECTOR,"h1")
    val=chrome.execute_script("return arguments[0].innerText",header)
    print(val)