import time
import random
from apscheduler.schedulers.background import BackgroundScheduler
from src.brain.engine import BrainEngine
from src.media.pipeline import MediaPipeline

class ContentScheduler:
    def __init__(self):
        self.scheduler = BackgroundScheduler()
        self.brain = BrainEngine()
        self.media = MediaPipeline()

    def job_generate_daily_content(self, topic: str, platform: str = "threads"):
        print(f"\n[Scheduler] Triggered daily content generation for topic: '{topic}' on {platform}...")
        
        # 1. Brain generates post content and visual prompt
        post_data = self.brain.generate_post(topic, platform)
        print("Generated Post Hook:", post_data.get("hook"))
        
        # 2. Media pipeline generates consistent image/visual payload
        image_prompt = post_data.get("image_prompt", topic)
        media_output = self.media.simulate_generation(image_prompt)
        print("Generated Media Output Path:", media_output)
        
        print("[Scheduler] Content ready for publishing queue.")
        return {
            "post": post_data,
            "media": media_output
        }

    def start(self):
        print("Starting Content Scheduler...")
        self.scheduler.start()

    def shutdown(self):
        self.scheduler.shutdown()
