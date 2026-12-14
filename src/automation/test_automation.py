from src.automation.browser import BrowserAutomation
from src.automation.actions import SocialActions

def test_automation_setup():
    print("Testing BrowserAutomation and SocialActions...")
    ba = BrowserAutomation(headless=True, session_profile="test_session")
    
    # We test initialization and helper methods without hitting live login walls
    print("User data dir:", ba.user_data_dir)
    actions = SocialActions(ba)
    print("SocialActions initialized successfully!")

if __name__ == "__main__":
    test_automation_setup()
