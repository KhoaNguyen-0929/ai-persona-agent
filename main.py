import json
from pathlib import Path

def load_persona():
    config_path = Path("config/persona.json")
    if config_path.exists():
        return json.loads(config_path.read_text())
    return {}

if __name__ == "__main__":
    persona = load_persona()
    print(f"Initializing AI Persona Engine for: {persona.get('name', 'Unknown')}...")
    print("Core system framework ready. Implement adapters and execution loops in src/.")
