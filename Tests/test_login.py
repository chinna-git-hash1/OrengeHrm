import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

from Pages.LoginPage import LoginPage


class Test_01_LoginPage:
    admin_url="https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
    username="Admin"
    password="admin123"


    def test_title_verification(self,setup):
        self.driver=setup
        self.driver.implicitly_wait(10)
        self.driver.get(self.admin_url)
        act_title=self.driver.title
        exp_title="OrangeHRM"
        if act_title == exp_title:
            assert True
            self.driver.close()
        else:
            self.driver.close()
            assert False
    def test_valid_login_page(self,setup):
        self.driver = setup
        self.driver.implicitly_wait(10)
        self.driver.get(self.admin_url)
        self.admin_lp=LoginPage(self.driver)
        self.admin_lp.enter_username(self.username)
        self.admin_lp.enter_password(self.password)
        self.admin_lp.click_login()
        act_dashboard_text=self.driver.find_element(By.XPATH,"//h6[normalize-space()='Dashboard']").text
        if act_dashboard_text == "Dashboard":
            assert True
            self.driver.close()
        else:
            self.driver.close()
            assert False

    def test_invalid_login_page(self,setup):
        self.driver = setup
        self.driver.implicitly_wait(10)
        self.driver.get(self.admin_url)
        self.admin_lp=LoginPage(self.driver)
        self.admin_lp.enter_username(self.invalid_username)
        self.admin_lp.enter_password(self.password)
        self.admin_lp.click_login()
        error_message=self.driver.find_element(By.XPATH,"//p[@class='oxd-text oxd-text--p oxd-alert-content-text']").text
        if error_message == "Invalid credentials":
            assert True
            self.driver.close()
        else:
            self.driver.close()
            assert False



