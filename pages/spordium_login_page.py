from playwright.sync_api import Page


class Loginpage:
    def __init__(self, page:Page):
        self.page = page 
        self.username_input = page.get_by_role("textbox", name="Your Phone or Email")   
        self.password_input = page.get_by_role("textbox", name="Password")  
        self.signin_button = page.locator("form").get_by_role("button", name="Sign In")
        
        
    def enter_username(self, username:str):
        self.username_input.click()
        self.username_input.fill(username)
        
    def enter_password(self, password:str):
        self.password_input.click()
        self.password_input.fill(password)

    def click_signin(self):
        self.signin_button.click()
        
    def login(self, username:str, password:str):
        self.enter_username(username)
        self.enter_password(password)
        self.click_signin()