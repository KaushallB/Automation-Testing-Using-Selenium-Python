from selenium import webdriver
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
def test_add_cookies(edge):
    edge.get("https://admlucid.com")
    time.sleep(5)
    edge.add_cookie({"name":"testData1","value":"cookie1 xdrtyu654321"})

    print(edge.get_cookie("testData1"))


def test_get_cookies(edge):
     edge.get("https://admlucid.com")
     time.sleep(2)
     print(edge.get_cookies())

     edge.add_cookie({"name":"sup","value":"cookie1 adasd1234"})
     print(f"After adding cookie:{edge.get_cookies()}")


def test_del_cookies(edge):
     edge.get("https://admlucid.com")
     time.sleep(2)

     edge.add_cookie({"name":"sup","value":"cookie1 adasd1234"})
     edge.add_cookie({"name":"hi","value":"cookiew adasd123467"})
     print(f"Before deleting cookies:{edge.get_cookies()}")

     edge.delete_cookie('hi')
     print(f"After deleting:{edge.get_cookies()}")

def test_del_all_cookies(edge):
     edge.get("https://admlucid.com")
     time.sleep(2)

     edge.add_cookie({"name":"sup","value":"cookie1 adasd1234"})
     edge.add_cookie({"name":"hi","value":"cookiew adasd123467"})
     print(f"Before deleting cookies:{edge.get_cookies()}")

     edge.delete_all_cookies()
     print(f"After deleting:{edge.get_cookies()}")


def test_add_Strict_cookie(edge):
    edge.get("https://admlucid.com/Identity/Account/Login")
    time.sleep(2)
    print(f"Before adding cookies:{edge.get_cookies()}")

    edge.add_cookie({"name":"C1","value":"cookie1 adasd1234",'sameSite':'Strict'})
    print(f"After adding cookies:{edge.get_cookie('C1')}")


def test_add_Lax_cookie(edge):
    edge.get("https://admlucid.com/Identity/Account/Login")
    time.sleep(2)
    print(f"Before adding cookies:{edge.get_cookies()}")

    edge.add_cookie({"name":"C2","value":"cookie1 adasd1234",'sameSite':'Lax'})
    print(f"After adding cookies:{edge.get_cookie('C1')}")
"""

def test_get_existing_cookies(edge):
    edge.get("https://admlucid.com/Identity/Account/Login")  
    time.sleep(5)  

    
    cookies = edge.get_cookies()

   
    for cookie in cookies:
        print("Cookie attributes")
        for key, value in cookie.items():
            print(f"{key}: {value}")