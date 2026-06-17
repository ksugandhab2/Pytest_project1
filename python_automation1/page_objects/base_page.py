import logging

from playwright.sync_api import Page , Locator
from python_automation1.helper.utils import log_message,LogLevel,take_screenshot

class BasePage:
    def __init__(self,page:Page):
        self.page=page
        self.logger=logging.getLogger(self.__class__.__name__)

    def safe_execute(self, action, action_name:str, *args):
        try:
            log_message(self.logger,f"Execution Action {action_name} with arguments {args}",LogLevel.INFO)
            action(*args)
        except Exception:
            log_message(self.logger,f"Action failed {action_name} with arguments {args}",LogLevel.ERROR)
            take_screenshot(self.page,action_name)
            raise 

    def click_element(self, locator:Locator):
        self.safe_execute(locator.click,"click_element")

    def type_text(self,locator:Locator,text:str):
        self.safe_execute(locator.fill,"type_text",text)

    def navigate_to(self,url:str):
        self.safe_execute(self.page.goto,"navigate_to", url)

    # def find_locator(self, *selectors, timeout: int = 3000) -> Locator:
    #     """Return the first locator that becomes visible from the given selectors.

    #     selectors: CSS/text selectors accepted by Playwright.
    #     timeout: per-selector visibility timeout in ms.
    #     """
    #     for sel in selectors:
    #         try:
    #             loc = self.page.locator(sel)
    #             if loc.is_visible(timeout=timeout):
    #                 return loc
    #         except Exception:
    #             continue
    #     raise RuntimeError(f"No visible locator found for selectors: {selectors}")

    # def press_key(self, locator: Locator, key: str):
    #     """Press a key on the given locator (e.g., Enter)."""
    #     self.safe_execute(locator.press, "press_key", key)