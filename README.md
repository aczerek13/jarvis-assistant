# J.A.R.V.I.S. - Local AI assistant (Marvel inspired)

Personal AI assistant built with Python, working fully locally. It is relying on language model launched by Ollama.
This project is being developed step by step. Ultimately, it is intended to support voice control, system automation and also
hardware integration (here ESP32).

## What is working for now? (Phase 1)
- Terminal-based chat with context memory.
- Customizable assistant personality by `system prompt`.
- Runs 100% locally (offline) using the **Bielik** model with Ollama.

## Development plan (roadmap)
- [x] Phase 1: Terminal chat + local AI model
- [ ] Phase 2: Speech-to-Text support (STT) + Text-to-Speech support (TTS)
- [ ] Phase 3: Tools and system actions (Tool Calling, weather, PC status)
- [ ] Phase 4: Hardware integration (ESP32) and containerization (Docker)

## Tech:
- Python 3.12+ (developed on 3.15)
- [Ollama](https://ollama.com/) (local LLM server)
- Model: `SpeakLeash/bielik-11b-v3.0-instruct:Q4_K_M`


## How to run?

1. Install [Ollama](https://ollama.com/) and download the model:
   ```bash
   ollama pull SpeakLeash/bielik-11b-v3.0-instruct:Q4_K_M
   ```
2. Clone repository and open the project directory:
   ```bash
   git clone https://github.com/YOUR_NICK/YOUR_REPO_NAME.git
   cd YOUR_REPO_NAME
   ```
3. Create and activate the virtual environment (`venv`), then install dependencies:
   ```bash
   python -m venv venv
   source venv/Scripts/activate   # Git Bash on Windows
   pip install -r requirements.txt
   ```
4. Run the assistant:
   ```bash
   python main.py
   ```