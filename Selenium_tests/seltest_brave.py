from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.options import Options as ChromeOptions
#from selenium.webdriver.brave.service import Service as braveService
#from selenium.webdriver.brave.options import Options as braveOptions

import time

import pytest

@pytest.fixture
def brave():
    
    brave_options = ChromeOptions()
    brave_options.binary_location = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
    driver = webdriver.Chrome(options=brave_options)
    driver.maximize_window()
    driver.implicitly_wait(10)  # Implicit wait for reliability
    yield driver
    #driver.quit()  # Uncommented to ensure cleanup
"""
def test_dropdown_age(brave):

    try:
        brave.get("https://admlucid.com/Home/WebElements")
        #brave.implicitly_wait(10)
        time.sleep(5)
        
        element=brave.find_element(by=By.NAME,value="age")
        select=Select(element)
        select.select_by_visible_text('13')
        
    except Exception as e:
        brave.save_screenshot('test_dropdown_age.png')
        print(f"Test Failed:{e}")
        raise

def test_dropdown_service(brave):
    try:
        brave.get("https://admlucid.com/Home/WebElements")
        time.sleep(5)

        element=brave.find_element(by=By.NAME,value="Service")
        select=Select(element)
        select.select_by_visible_text('Interest Classes')

    except Exception as e:
        brave.save_screenshot('test_dropdown_service.png')
        print(f"Test Failed:{e}")
        raise
"""

def test_submit_form(brave):
    try:
        brave.get("https://admlucid.com/Home/WebElements")
        time.sleep(3)

        try:
            name=brave.find_element(by=By.NAME,value="Name")
            name.clear()
            name.send_keys("Ram")
        except Exception:
             print("Couldn't find Element")
             
        try:
            email=brave.find_element(by=By.NAME,value="EMail")
            email.clear()
            email.send_keys("Ramu@gmail.com")
        except Exception:
             print("Couldn't find Element")

        try:
            phone=brave.find_element(by=By.NAME,value="Telephone")
            phone.clear()
            phone.send_keys("988824324")
        except Exception:
             print("Couldn't find Element")

        brave.execute_script("window.scrollTo(0, 300);")
        time.sleep(2)

        try:
            radio=brave.find_element(by=By.XPATH,value="/html/body/div[2]/div/section[1]/div/div[2]/div[2]/div[2]/div/div/input")
            radio.click()
            if(radio.is_selected()):
                    print("It is selected") 
        except Exception:
             print("Couldn't find Element")
        brave.execute_script("window.scrollTo(0, 300);")
        time.sleep(2)

        try:
            element1=brave.find_element(by=By.NAME,value="age")
            select=Select(element1)
            select.select_by_visible_text('11')
            time.sleep(2)
            brave.execute_script("window.scrollTo(0, 300);")
            time.sleep(2)
        except Exception:
             print("Couldn't find Element")

        try:
            element2=brave.find_element(by=By.NAME,value="Service")
            select=Select(element2)
            select.select_by_visible_text('Child Care')
        except Exception:
             print("Couldn't find Element")
        

        brave.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        
        try:
            submit=brave.find_element(by=By.NAME,value="Submit")
        
            submit.click()

            time.sleep(5)

            brave.switch_to.alert.accept()

        except Exception:
             print("Couldn't find Element")

    except Exception as e:
        brave.save_screenshot('test_form_submit.png')
        print(f"Test Failed:{e}")
        raise



"""
def test_window(brave):
        try:
                brave.get("http://localhost:3000/login")
                time.sleep(3)

                original_window=brave.current_window_handle

                email_input = brave.find_element(By.NAME, "email")
                email_input.clear()
                email_input.send_keys("Kaushalaa@gmail.com")
                print("Entered email")

        
                password_input = brave.find_element(By.NAME, "password")
                password_input.clear()
                password_input.send_keys("Kaushal@123")  
                print("Entered password")

                login_button = brave.find_element(By.XPATH, "//button[text()='Login']")
                login_button.click()
                time.sleep(5)

                try:
                    print("Capturing original window handle")
                    original_window = brave.current_window_handle
                    print(f"Original window handle: {original_window}")
                except Exception:
                    print("Couldn't capture original window handle")

                try:
                    print("Opening a new blank tab")
                    brave.execute_script("window.open();")
                    time.sleep(2)
                except Exception:
                    print("Couldn't open a new tab")
                
                try:
                    print(f"Number of window handles after opening new tab: {len(brave.window_handles)}")
                    print(f"All window handles: {brave.window_handles}")
                    for window_handle in brave.window_handles:
                        if window_handle != original_window:
                            print(f"Switching to new window handle: {window_handle}")
                            brave.switch_to.window(window_handle)
                            break
                        print(f"Current window handle after switching: {brave.current_window_handle}")
                except Exception:
                    print("Couldn't switch to the new window")

                try:
                    print("Navigating to the login page in the new tab")
                    brave.get("http://localhost:3000/buysell")
                    time.sleep(3)
                except Exception:
                    print("Couldn't navigate to the login page in the new tab")
                        
                       
                        
                
                title=brave.title
                print("New Tab Title is :" +title.__str__())
                assert title=="Stock Sense"

               
        
        except Exception as e:
                brave.save_screenshot('Window.png')
                print(f"Test Failed:{e}")
                raise 


def test_windowhandle2(brave):
    brave.get("https://www.alberta.ca/about-the-alberta-public-service")
    time.sleep(5)
    print("Page Title is "+brave.title .__str__())
    original_window = brave.current_window_handle
    #Open another tab go to the jobs board
    brave.find_element(by=By.XPATH,value='//*[@id="nain"]/div/div[2]/div[2]/div/div/p/a[2]').click()
    time.sleep(5)
    for window_handle in brave.window_handles:
        if window_handle != original_window:
            brave.switch_to.window(window_handle)
            break

    title = brave.title
    print("New Tab Title is "+ title.__str__())
    assert title == "Government of Alberta Jobs"
    Location = brave.find_element(by=By.NAME, value="locationsearch")
    search = brave.find_element(by=By.XPATH, value='//=[@id="search-wrapper"]/div[1]/form/div/div/div[2]/div[2]/div/input')
    Location.clear()
    Location.send_keys("Ednonton")
    search.click()

    time.sleep(5)
"""

                     



            