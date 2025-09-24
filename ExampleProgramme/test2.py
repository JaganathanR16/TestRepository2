'''
pytest test1.py --html=report1.html
pytest test2.py
'''

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import csv
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys  # Tab key

class TestAutomation:
    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        cls.driver.maximize_window()
        cls.userid = ""
        cls.password = ""
        cls.ExamCycle=""
        cls.ExamSeries=""
        cls.SubjectCode=""
        cls.Template=""       
        print("Browser Launched Successfully")

    # @classmethod
    # def teardown_class(cls):
    #     cls.driver.quit()
    #     print("Browser Closed Successfully")

    ####################################################################
    def read_credentials(self, file_path):
        """Reads credentials from CSV file."""
        with open(file_path, mode='r') as file:
            csv_reader = csv.DictReader(file)
            for row in csv_reader:
                self.userid = row['UserID']
                self.password = row['Password']
                break

    #Login Page
    def test_login(self):
        """Tests login functionality."""
        self.read_credentials('1_AI_QA_MasterData_CSV/useridpw.csv')# user id password file name should be here
        self.driver.get("http://172.25.8.162/") # application user for testing 
        time.sleep(3)
        
        userid_field = self.driver.find_element(By.NAME, 'email')
        userid_field.send_keys(self.userid)
        time.sleep(1)

        password_field = self.driver.find_element(By.NAME, 'password')
        password_field.send_keys(self.password)
        time.sleep(10)

                                                       
        login_button = self.driver.find_element(By.XPATH, "/html/body/div[1]/div/div/div/div/div[1]/div/div/div[2]/div/div/div/form/div[3]/div[2]/button")
        login_button.click()
        time.sleep(5)
        #assert "Dashboard" in self.driver.title
        print("Login Successful")

            ####################################################################
    # Click on Confirmation Button
    def test_confirm_login(self):
        """Clicks the confirmation button after login."""    
        confirm_button = self.driver.find_element(By.XPATH, '/html/body/div[2]/div/div[1]/div/div/div[3]/button[1]')
        confirm_button.click()
        print("Confirmation Successful")
        time.sleep(5)
    ########################################################################################################################