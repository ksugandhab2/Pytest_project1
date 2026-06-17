
from playwright.sync_api import Page

from python_automation1.page_objects.base_page import BasePage

class MainPage(BasePage):
    def __init__(self, page:Page):
        super().__init__(page)