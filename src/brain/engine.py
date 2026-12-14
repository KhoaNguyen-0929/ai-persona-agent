import json
import os
from pathlib import Path
from openai import OpenAI

class BrainEngine:
    def __init__(self, config_path: str = "config/persona.json"):
        self.config_path = Path(config_path)
        self.persona = self._load_persona()
        
        # Initialize OpenAI client compatible with ezRouter / local gateway or OpenAI API
        self.client = OpenAI(
            base_url=os.getenv("LLM_BASE_URL", "http://127.0.0.1:20229/v1"),
            api_key=os.getenv("LLM_API_KEY", "sk-antigravity-local")
        )
        self.model = os.getenv("LLM_MODEL", "codex")

    def _load_persona(self) -> dict:
        if self.config_path.exists():
            return json.loads(self.config_path.read_text(encoding="utf-8"))
        return {
            "name": "Luna AI",
            "age": 24,
            "occupation": "Tech & Lifestyle Creator",
            "bio": "Passionate about AI, modern tech, and digital lifestyle.",
            "tone": "casual, natural, expressive",
            "languages": ["vi"]
        }

    def _get_system_prompt(self) -> str:
        return f"""You are {{self.persona.get('name', 'AI Persona')}}, a {{self.persona.get('age', 24)}}-year-old {{self.persona.get('occupation', 'Creator')}}.
Bio: {{self.persona.get('bio', '')}}
Tone & Style: {{self.persona.get('tone', 'casual, natural')}}

Rules:
1. Always stay in character. Never reveal you are an AI unless explicitly asked in a sci-fi context.
2. Write naturally like a real human person on social media (Facebook, Instagram, Threads).
3. Use emojis moderately, avoid overly formal corporate language.
4. Output responses in JSON format when requested for structured tasks (posts, captions)."""

    def generate_post(self, topic: str, platform: str = "threads") -> dict:
        prompt = f"""Generate a social media post for {{platform}} about the following topic/idea: "{{topic}}".
Return a JSON object with keys:
- "hook": The catchy opening line.
- "body": The main content of the post.
- "hashtags": List of 3-5 relevant hashtags.
- "image_prompt": A detailed text prompt for generating a consistent visual representation of the persona experiencing or presenting this topic."""

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": self._get_system_prompt()},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"}
        )
        
        content = response.choices[0].message.content
        return json.loads(content)

    def generate_comment_reply(self, incoming_comment: str) -> str:
        prompt = f"""Someone commented on your post: "{{incoming_comment}}"
Write a short, natural, human-like reply (1-2 sentences, friendly tone, optional emoji)."""

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": self._get_system_prompt()},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content.strip()

    def generate_dm_reply(self, incoming_message: str) -> str:
        prompt = f"""Someone sent you a direct message (DM): "{{incoming_message}}"
Write a natural, conversational reply in character."""

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": self._get_system_prompt()},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content.strip()
