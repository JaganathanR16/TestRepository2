

'''
pytest test1.py --html=report1.html
pytest AMITYDownload.py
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
        self.read_credentials('1_AI_QA_MasterData_CSV/useridpw2.csv')# user id password file name should be here
        self.driver.get("https://amizone.net/adminamizone/index.aspx") # application user for testing 
        time.sleep(3)
        
        userID_field = self.driver.find_element(By.NAME, 'txtUser_name')
        userID_field.send_keys(self.userid)
        time.sleep(1)

        userPW_field = self.driver.find_element(By.NAME, 'txtPass_word')
        userPW_field.send_keys(self.password)
        time.sleep(10)

        login_button = self.driver.find_element(By.XPATH, "/html/body/form/div[3]/div[1]/div[2]/div[1]/div[1]/div[1]/center/input")
        login_button.click()
        time.sleep(5)
        #assert "Dashboard" in self.driver.title
        print("Login Successful")


        # popup_message1 = self.driver.find_element(By.XPATH, "/html/body/form/div[41]/div/div/div[1]/button")
        # popup_message1.click()
        # time.sleep(5)
        #assert "Dashboard" in self.driver.title
        # print("popup_message1 Clicked Successful")


        plusbutton_1 = self.driver.find_element(By.XPATH, "/html/body/form/div[3]/div/table/tbody/tr/td[1]/a/img")
        plusbutton_1.click()
        time.sleep(5)
        #assert "Dashboard" in self.driver.title
        print("plusbutton_1 Clicked Successful")

        plusbutton_2 = self.driver.find_element(By.XPATH, "/html/body/form/div[3]/div/div/table[1]/tbody/tr/td[2]/a/img")
        plusbutton_2.click()
        time.sleep(5)
        #assert "Dashboard" in self.driver.title
        print("plusbutton_2 Clicked Successful")

        plusbutton_3 = self.driver.find_element(By.XPATH, "/html/body/form/div[3]/div/div/div/table/tbody/tr/td[3]/a/img")
        plusbutton_3.click()
        time.sleep(5)
        #assert "Dashboard" in self.driver.title
        print("plusbutton_3 Clicked Successful")

        plusbutton_4 = self.driver.find_element(By.XPATH, "/html/body/form/div[3]/div/div/div/div/table/tbody/tr/td[4]/a/img")
        plusbutton_4.click()
        time.sleep(5)
        #assert "Dashboard" in self.driver.title
        print("plusbutton_4 Clicked Successful")

        print_QP_5 = self.driver.find_element(By.XPATH, "/html/body/form/div[3]/div/div/div/div/div/table/tbody/tr/td[6]/a")
        print_QP_5.click()
        time.sleep(5)
        #assert "Dashboard" in self.driver.title
        print("print_QP_5 Clicked Successful")


        

            ####################################################################
    # Click on Confirmation Button
    # def test_confirm_login(self):
    #     """Clicks the confirmation button after login."""    
    #     confirm_button = self.driver.find_element(By.XPATH, '/html/body/div[2]/div/div[1]/div/div/div[3]/button[1]')
    #     confirm_button.click()
    #     print("Confirmation Successful")
    #     time.sleep(5)
    ########################################################################################################################