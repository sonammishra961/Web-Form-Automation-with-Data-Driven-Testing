import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

data = pd.read_csv("test_data.csv")  # Columns: first_name,last_name,email

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()

driver.get("https://www.techlistic.com/p/selenium-practice-form.html")
time.sleep(2)

for index, row in data.iterrows():
    driver.find_element(By.NAME, "firstname").clear()
    driver.find_element(By.NAME, "firstname").send_keys(row["first_name"])

    driver.find_element(By.NAME, "lastname").clear()
    driver.find_element(By.NAME, "lastname").send_keys(row["last_name"])

    driver.find_element(By.NAME, "email").clear()
    driver.find_element(By.NAME, "email").send_keys(row["email"])

    print(f"Form filled for {row['first_name']} {row['last_name']}")
    time.sleep(1)

driver.quit()

