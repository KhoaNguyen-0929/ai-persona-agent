import time
import random
from pathlib import Path
from playwright.sync_api import sync_playwright

class BrowserAutomation:
    def __init__(self, headless: bool = True, session_profile: str = "default"):
        self.headless = headless
        self.session_profile = session_profile
        self.user_data_dir = Path(f"output/sessions/{session_profile}")
        self.user_data_dir.mkdir(parents=True, exist_ok=True)
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None

    def start(self):
        self.playwright = sync_playwright().start()
        # Launch persistent context to save cookies, login state, and session
        self.context = self.playwright.chromium.launch_persistent_context(
            user_data_dir=str(self.user_data_dir),
            headless=self.headless,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--no-sandbox",
                "--disable-infobars",
                "--start-maximized"
            ],
            viewport={"width": 1280, "height": 800},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        self.page = self.context.pages[0] if self.context.pages else self.context.new_page()
        return self.page

    def human_delay(self, min_seconds: float = 2.0, max_seconds: float = 5.0):
        delay = random.uniform(min_seconds, max_seconds)
        time.sleep(delay)

    def human_type(self, selector: str, text: str):
        self.page.click(selector)
        self.human_delay(0.5, 1.2)
        for char in text:
            self.page.type(selector, char, delay=random.randint(50, 200))
            if random.random() < 0.05:
                self.human_delay(0.3, 0.7)  # Pause like thinking

    def close(self):
        if self.context:
            self.context.close()
        if self.playwright:
            self.playwright.stop()
