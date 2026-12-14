# AI Virtual Persona & Social Media Automation Engine

An autonomous AI agent engine designed to manage virtual influencer profiles across Facebook, Instagram, and Threads with consistent identity, autonomous posting, automated DM/comment replies, and human-like interaction loops.

## Architecture
- **`src/brain/`**: LLM Persona engine for generating content, captions, and contextual chat replies.
- **`src/media/`**: Image and video processing pipelines for face-consistency and media generation.
- **`src/platforms/`**: Platform adapters (Facebook, Instagram, Threads via API & Browser automation).
- **`src/automation/`**: Playwright-based anti-detect browser automation with human-like random delays.
- **`src/scheduler/`**: Autonomous cron/task runner for scheduling posts and engagement loops.
