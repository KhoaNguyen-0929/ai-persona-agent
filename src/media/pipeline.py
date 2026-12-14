import os
import json
from pathlib import Path

class MediaPipeline:
    def __init__(self, config_path: str = "config/persona.json"):
        self.config_path = Path(config_path)
        self.persona = self._load_persona()
        self.reference_face_dir = Path("assets/reference_faces")
        self.reference_face_dir.mkdir(parents=True, exist_ok=True)
        self.output_dir = Path("output/media")
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def _load_persona(self) -> dict:
        if self.config_path.exists():
            return json.loads(self.config_path.read_text(encoding="utf-8"))
        return {}

    def get_base_face_descriptor(self) -> dict:
        """
        Returns the physical descriptors and reference face image paths
        to ensure consistency across different scene prompts.
        """
        return {
            "character_name": self.persona.get("name", "Luna"),
            "face_features": self.persona.get("face_features", "East Asian female, 24 years old, expressive brown eyes, soft jawline, natural dark hair"),
            "reference_images": [str(p) for p in self.reference_face_dir.glob("*.jpg")] + [str(p) for p in self.reference_face_dir.glob("*.png")]
        }

    def build_consistent_prompt(self, scene_description: str) -> str:
        """
        Combines the base character face description with the new scene description
        to maintain visual identity in text-to-image prompts.
        """
        descriptor = self.get_base_face_descriptor()
        base_face = descriptor["face_features"]
        
        full_prompt = f"Portrait of {descriptor['character_name']}, {base_face}, {scene_description}, highly detailed, photorealistic, 8k resolution, natural lighting, consistent facial features."
        return full_prompt

    def generate_image_task(self, scene_description: str) -> dict:
        """
        Prepares the generation payload and prompt for Stable Diffusion / ComfyUI / Midjourney / DALL-E.
        In full execution, this triggers local Stable Diffusion (WebUI API) or ComfyUI with IP-Adapter / ReActor.
        """
        prompt = self.build_consistent_prompt(scene_description)
        
        task_payload = {
            "prompt": prompt,
            "negative_prompt": "deformed, bad anatomy, disfigured, poorly drawn face, mutation, extra limbs, ugly, blurry, different face",
            "width": 1080,
            "height": 1350,  # Standard Instagram/Threads portrait ratio (4:5)
            "steps": 30,
            "cfg_scale": 7.5,
            "face_swap_reference": self.get_base_face_descriptor()["reference_images"]
        }
        
        return task_payload

    def simulate_generation(self, scene_description: str) -> str:
        """
        Simulates generation output path for pipeline testing.
        """
        task = self.generate_image_task(scene_description)
        output_path = self.output_dir / f"generated_{abs(hash(scene_description))}.png"
        
        # Log metadata
        meta_path = output_path.with_suffix(".json")
        meta_path.write_text(json.dumps(task, indent=2), encoding="utf-8")
        
        return str(output_path)
