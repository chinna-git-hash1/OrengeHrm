from selenium import webdriver
from selenium.webdriver.common.by import By


class LoginPage:

    textbox_username_name="username"
    textbox_password_name="password"
    clk_login_btn_xpath="//button[@type='submit']"

    def __init__(self,driver):
        self.driver=driver

    def enter_username(self,username):
        self.driver.find_element(By.NAME,self.textbox_username_name).send_keys(username)

    def enter_password(self,password):
        self.driver.find_element(By.NAME,self.textbox_password_name).send_keys(password)

    def click_login(self):
        self.driver.find_element(By.XPATH,self.clk_login_btn_xpath).click()
