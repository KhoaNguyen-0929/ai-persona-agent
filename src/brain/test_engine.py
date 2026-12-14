import os
from src.brain.engine import BrainEngine

def test_brain_initialization():
    print("Testing BrainEngine initialization...")
    engine = BrainEngine()
    print("Persona loaded:", engine.persona)
    assert engine.persona["name"] is not None
    print("BrainEngine initialized successfully!")

if __name__ == "__main__":
    test_brain_initialization()
