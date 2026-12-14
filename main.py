from src.scheduler.runner import ContentScheduler

if __name__ == "__main__":
    print("=== AI Persona & Social Media Automation Engine ===")
    scheduler = ContentScheduler()
    
    # Run a test content generation job immediately
    sample_topic = "Why building in public with AI agents changes everything for solopreneurs."
    result = scheduler.job_generate_daily_content(sample_topic, platform="threads")
    
    print("\nPipeline Test Completed Successfully!")
    print("Result Summary:", result)
