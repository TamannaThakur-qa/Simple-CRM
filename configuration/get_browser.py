from selenium import webdriver
class OpenBrowser:

 def chrome(self):
    driver = webdriver.Chrome()
    driver.maximize_window()
    return driver

 def firefox(self):
     driver = webdriver.Firefox()
     driver.maximize_window()
     return driver
 def edge(self):
     driver = webdriver.Edge()
     driver.maximize_window()
     return driver

 