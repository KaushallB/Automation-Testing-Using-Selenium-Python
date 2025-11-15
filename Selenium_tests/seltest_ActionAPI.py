from selenium import webdriver
from selenium.webdriver import ActionChains,Keys
from selenium.webdriver.common.actions.wheel_input import ScrollOrigin
from selenium.webdriver.common.by import By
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
"""
def test_sendkeys(edge):
    edge.get("https://admlucid.com/Home/WebElements")
    time.sleep(2)
    tb=edge.find_element(by=By.ID,value="Text4")
    ActionChains(edge)\
        .move_to_element(tb)\
        .pause(2)\
        .click_and_hold()\
        .pause(2)\
        .send_keys("I am testing")\
        .perform()
    time.sleep(2)

def test_shift_down(edge):
    edge.get("https://admlucid.com/Home/WebElements")
    time.sleep(2)
    tb=edge.find_element(by=By.XPATH,value="/html/body/div[1]/main/table/tbody/tr[4]/td[5]/input")
    ActionChains(edge)\
        .move_to_element(tb)\
        .pause(2)\
        .click_and_hold()\
        .key_down(Keys.SHIFT)\
        .send_keys("writing text") \
        .perform()

    print(tb.get_attribute('value'))
    time.sleep(5)


def test_shift_up_down(edge):
    edge.get("https://admlucid.com/Home/WebElements")
    time.sleep(2)
    tb=edge.find_element(by=By.XPATH,value="/html/body/div[1]/main/table/tbody/tr[4]/td[5]/input")
    ActionChains(edge)\
        .move_to_element(tb)\
        .pause(2)\
        .click_and_hold()\
        .key_down(Keys.SHIFT)\
        .send_keys("ci") \
        .key_up(Keys.SHIFT)\
        .send_keys("cd")\
        .perform()

    print(tb.get_attribute('value'))
    time.sleep(5)

def test_shortcut(edge):
    edge.get("https://admlucid.com/Home/WebElements")
    time.sleep(2)
    tb=edge.find_element(by=By.ID,value="Text4")
    ActionChains(edge)\
        .send_keys_to_element(tb,"Selenium")\
        .perform()
    
    print(tb.get_attribute('value'))
    time.sleep()


def test_copy_paste(edge):
    edge.get("https://admlucid.com/Home/WebElements")
    time.sleep(2)
    tb=edge.find_element(by=By.ID,value="TextArea1")
    ctrl=Keys.CONTROL
    ActionChains(edge)\
        .move_to_element(tb)\
        .pause(1)\
        .click_and_hold()\
        .send_keys("PythonSelenium")\
        .send_keys(Keys.ARROW_LEFT)\
        .key_down(Keys.SHIFT)\
        .send_keys(Keys.ARROW_UP)\
        .key_up(Keys.SHIFT)\
        .key_down(ctrl)\
        .send_keys('xvv')\
        .key_up(ctrl)\
        .perform()
    print(tb.get_attribute('value'))
    time.sleep(5)


#rightclick
def test_ClickContent(edge):
    edge.get("https://admlucid.com/Home/WebElements")
    time.sleep(2)
    clickable=edge.find_element(By.CSS_SELECTOR,"#Submit4")
    ActionChains(edge)\
        .context_click(clickable)\
        .perform()
    
    time.sleep(3)



def test_doubleclick(edge):
    edge.get("https://admlucid.com/Home/WebElements")
    time.sleep(2)
    clickable=edge.find_element(By.CSS_SELECTOR,"#Submit4")
    ActionChains(edge)\
        .double_click(clickable)\
        .perform()
    
    time.sleep(3)
    

def test_drag_drop(edge):
    edge.get("https://admlucid.com/Home/WebElements")
    time.sleep(2)
    draggable=edge.find_element()
    droppable=edge.find_element()
    redroppable=edge.find_element()
    ActionChains(edge)\
        .drag_and_drop(draggable,droppable)\
        .perform()
    ActionChains(edge)\
        .drag_and_drop(draggable,droppable)\
        .perform()
    
    time.sleep(3) 

  

def test_sroll_bottom(edge):
    edge.get("https://admlucid.com/Home/WebElements")
    time.sleep(2)
    footer=edge.find_element(by=By.TAG_NAME,value="footer")
    ActionChains(edge)\
        .scroll_to_element(footer)\
        .perform()
    time.sleep(3)
  """

def test_sroll_Random(edge):
    edge.get("https://admlucid.com/Home/WebElements")
    time.sleep(2)
    scroll_origin=ScrollOrigin.from_viewport(10,10
                                             )
    
    ActionChains(edge)\
        .scroll_from_origin(scroll_origin,20,20)\
        .perform()
    time.sleep(3)
    

        


