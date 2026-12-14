import random
from src.automation.browser import BrowserAutomation

class SocialActions:
    def __init__(self, browser_automation: BrowserAutomation):
        self.ba = browser_automation
        self.page = self.ba.page

    def simulate_scrolling_feed(self, scroll_count: int = 3):
        """Simulates a human scrolling down the feed, pausing to read."""
        for i in range(scroll_count):
            scroll_pixels = random.randint(300, 700)
            self.page.evaluate(f"window.scrollBy(0, {scroll_pixels});")
            print(f"Scrolled feed iteration {i+1} by {scroll_pixels}px")
            self.ba.human_delay(3.0, 7.0)

    def simulate_random_engagement(self):
        """Simulates random reading and interacting behavior."""
        print("Simulating human feed browsing...")
        self.simulate_scrolling_feed(scroll_count=2)
