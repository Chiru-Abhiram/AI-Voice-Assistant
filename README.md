# Voice-Enabled AI Assistant

A Python CLI voice assistant that captures microphone audio, transcribes speech to text, generates concise AI responses, and speaks the reply back using Groq's APIs.

## Features
- **Microphone Recording**: Push-to-start / push-to-stop mono audio recording via `sounddevice` and `soundfile`.
- **Speech-to-Text (STT)**: Transcribes recorded `.wav` audio with `whisper-large-v3-turbo`.
- **LLM Reasoning**: Generates concise answers using `openai/gpt-oss-120b`.
- **Text-to-Speech (TTS)**: Streams voice responses with `canopylabs/orpheus-v1-english` (`troy` voice) and plays them back automatically.

## Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd AI_Assisstant
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your API key**
   Copy `.env.example` to `.env` and add your Groq API key:
   ```bash
   cp .env.example .env
   ```
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

5. **Run the assistant**
   ```bash
   python main.py
   ```
