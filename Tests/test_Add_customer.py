import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from Pages.AddCustomer import AddCustomer
from Pages.LoginPage import LoginPage


class Test_002_AddCustomer:
    admin_url = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
    username = "Admin"
    password = "admin123"

    def test_add_customer(self, setup):
        self.driver = setup
        self.driver.implicitly_wait(10)
        self.driver.get(self.admin_url)
        self.admin_lp =LoginPage(self.driver)
        self.admin_lp.enter_username(self.username)
        self.admin_lp.enter_password(self.password)
        self.admin_lp.click_login()
        self.driver.maximize_window()
        self.addcust = AddCustomer(self.driver)
        self.addcust.click_pim()
        self.addcust.click_add()
        self.addcust.enter_fname("chinna")
        time.sleep(2)
        self.addcust.enter_midname("babu")
        time.sleep(2)
        self.addcust.enter_lname("tippana")
        time.sleep(2)
        self.addcust.enterEmpid("12345")
        time.sleep(2)
        self.addcust.click_save()
        time.sleep(2)
