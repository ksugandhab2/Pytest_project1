from playwright.sync_api import Page, expect


class SocialMediaLinksPage:
    def __init__(self, page: Page):
        self.page = page
        self.url = "https://www.goindigo.in/"

    def open_homepage(self):
        self.page.goto(self.url, wait_until="domcontentloaded")
        self.page.wait_for_load_state("networkidle")

    def get_all_links(self):
        links = self.page.locator("a").evaluate_all("""
            elements => elements
                .map(a => a.href)
                .filter(href => href && href.trim() !== "")
        """)
        return list(set(links))

    def get_social_media_links(self):
        all_links = self.get_all_links()

        social_keywords = [
            "facebook",
            "instagram",
            "twitter",
            "x.com",
            "linkedin",
            "youtube"
        ]

        social_links = [
            link for link in all_links
            if any(keyword in link.lower() for keyword in social_keywords)
        ]

        return social_links