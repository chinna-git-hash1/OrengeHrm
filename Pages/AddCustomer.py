from selenium.webdriver.common.by import By


class AddCustomer:

    click_pim_xpath="//span[text()='PIM']"
    click_add_btn_xpath="//button[normalize-space()='Add']"
    enter_firstname_name="firstName"
    enter_midname_name="middleName"
    enter_lastname_name="lastName"
    enter_empid_xpath="//div[@class='oxd-input-group oxd-input-field-bottom-space']//div//input[@class='oxd-input oxd-input--active']"
    click_save_xpath="//button[normalize-space()='Save']"

    def __init__(self,driver):
        self.driver=driver

    def click_pim(self):
        self.driver.find_element(By.XPATH,self.click_pim_xpath).click()

    def click_add(self):
        self.driver.find_element(By.XPATH,self.click_add_btn_xpath).click()

    def enter_fname(self,firstname):
        self.driver.find_element(By.NAME,self.enter_firstname_name).send_keys(firstname)

    def enter_midname(self,midname):
        self.driver.find_element(By.NAME,self.enter_midname_name).send_keys(midname)

    def enter_lname(self,lastname):
        self.driver.find_element(By.NAME,self.enter_lastname_name).send_keys(lastname)

    def enterEmpid(self,empid):
        self.driver.find_element(By.XPATH, self.enter_empid_xpath).clear()
        self.driver.find_element(By.XPATH,self.enter_empid_xpath).send_keys(empid)

    def click_save(self):
        self.driver.find_element(By.XPATH,self.click_save_xpath).click()