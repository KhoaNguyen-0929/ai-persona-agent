from src.media.pipeline import MediaPipeline

def test_media_pipeline():
    print("Testing MediaPipeline...")
    pipeline = MediaPipeline()
    
    # Add face features to persona config if not present
    pipeline.persona["face_features"] = "East Asian female, 24 years old, natural makeup, warm smile"
    
    scene = "enjoying coffee at a sunlit rooftop cafe in Tokyo"
    prompt = pipeline.build_consistent_prompt(scene)
    print("Generated Consistent Prompt:", prompt)
    
    task = pipeline.generate_image_task(scene)
    print("Generation Task Payload:", task)
    
    simulated_output = pipeline.simulate_generation(scene)
    print("Simulated Output Path:", simulated_output)
    print("MediaPipeline test passed successfully!")

if __name__ == "__main__":
    test_media_pipeline()
