import time

from selenium import webdriver
from selenium.webdriver.common.by import By


class Login:
    def login(self):
        driver = webdriver.Chrome()

        driver.get("https://powercrm.crm8.dynamics.com/main.aspx?appid=2a332e27-b9e3-ef11-be21-000d3af29543&pagetype=entitylist&etn=df_lead&viewid=0761717c-ef68-ef11-a670-000d3af2157d&viewType=1039")
        time.sleep(10)
        driver.maximize_window()
        username = driver.find_element(By.XPATH,"//input[@name='loginfmt']")
        username.send_keys("tamanna.thakur@defactoinfotech.com")
        time.sleep(3)
        next = driver.find_element(By.XPATH,"//input[@data-report-event='Signin_Submit']")
        next.click()
        time.sleep(3)
        password = driver.find_element(By.XPATH,"//input[@name='passwd']")
        password.send_keys("Defacto%98765432100000%")
        time.sleep(3)
        # driver.switch_to.frame((0))
        signin = driver.find_element(By.XPATH,"//input[@type='submit']")
        signin.click()
        time.sleep(10)

        new = driver.find_element(By.XPATH,"//img[@title='New']")
        new.click()
        time.sleep(10)
        print("Browser opened")

obj = Login()
obj.login()