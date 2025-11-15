import time

from selenium import webdriver

from selenium.webdriver.common.by import By

import pytest

import csv

@pytest.fixture()
def edge():
    driver=webdriver.Edge()
    driver.maximize_window()
    yield driver
"""
@pytest.mark.parametrize("golf",['Kaushal','Golf Vacations','Aaryan'])
def test_search(edge,golf):
    edge.get("https://admlucid.com/Golf")
    time.sleep(5)

    searchbox=edge.find_element(by=By.NAME,value="SearchString")
    button=edge.find_element(by=By.XPATH,value="/html/body/div[1]/main/table[1]/tbody/tr/td[1]/form/button")

    searchbox.send_keys(golf)
    button.click()
"""
def load_csv():
    with open("C:/Users/Acer/Desktop/Internship_Automation_Testing/data/test.csv") as file:
        lines = file.readlines()  # Read all lines into a list
        clean_lines=[]
        for line in lines:
            clean=line.strip()
            clean_lines.append(clean) #[line.strip() for line in lines]
        return  clean_lines
    
@pytest.mark.parametrize("golf",load_csv())
def test_selectCountry(edge,golf):
    edge.get("https://admlucid.com/Golf")
    time.sleep(2)

    selection=edge.find_element(by=By.NAME,value="CurrentFilter")
    filter=edge.find_element(by=By.XPATH,value="/html/body/div[1]/main/table[1]/tbody/tr/td[2]/form/fieldset/button")

    selection.send_keys(golf)
    filter.click()

