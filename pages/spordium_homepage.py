
from playwright.sync_api import Page, expect
class Homepage:
    def __init(self,page:Page):
        self.page = page
        self.menu_button = page.get_by_role("button", name="Menu")
        self.signin_link = page.get_by_text("Sign In", exact=True)
        self.players_teams_match_tournament_link = page.get_by_text("Players Teams Match Tournament")
        self.teams_link = page.get_by_role("link", name="Teams")
        self.match_link = page.get_by_role("link", name="Match")
        self.tournament_link = page.get_by_role("link", name="Tournament")
    
    def click_menu(self):
        expect(self.menu_button).to_be_visible()
        self.menu_button.click()
        
    def click_signin(self):
        self.signin_link.click()    
        
    def click_players_teams_match_tournament(self):     
        self.players_teams_match_tournament_link.click()
        
    def click_teams(self):
        self.teams_link.click() 
        
    def click_match(self):
        self.match_link.click() 
    
    def click_tournament(self):
        self.tournament_link.click()
        