import re
from playwright.sync_api import Page, expect
from pages.spordium_homepage import Homepage



def test_example(page: Page) -> None:
    page.goto("https://spordium.com/")
    page.get_by_role("button", name="Menu").click()
    page.get_by_text("Sign In", exact=True).click()
    page.get_by_role("textbox", name="Your Phone or Email").click()
    page.get_by_role("textbox", name="Your Phone or Email").fill("adibatinne@gmail.com")
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill("12345678")
    page.locator("form").get_by_role("button", name="Sign In").click()
    page.get_by_text("Players Teams Match Tournament").click()
    page.get_by_role("link", name="Teams").click()
    page.get_by_role("link", name="Match").click()
    page.get_by_role("link", name="Tournament").click()
