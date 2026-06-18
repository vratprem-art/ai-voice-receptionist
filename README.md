# AI Voice Receptionist Backend 🎙️🤖

A backend webhook service for powering AI voice agents (via Vapi.ai or Retell AI) that can answer inbound phone calls, sound like a human, and book appointments for dental clinics, salons, and law firms.

## 🌟 Business Value
- **24/7 Phone Answering:** Never miss a client call again.
- **Cost Effective:** Costs $0.10/min compared to $15/hr for a human receptionist.
- **Instant Booking:** Connects directly with Google Calendar or Calendly via API.

## 🛠️ Tech Stack
- **Framework:** Python, FastAPI
- **Voice APIs:** Vapi.ai / ElevenLabs
- **Logic:** Custom Functions (Function Calling) for database lookups during the call.

## 🚀 Key Features
- **Dynamic Prompting:** The AI changes its prompt based on caller ID (e.g., welcoming a returning VIP client).
- **Tool Execution:** The bot can trigger a `check_availability` function mid-conversation to check calendar slots.
- **Call Transcription & Summary:** Sends an SMS summary of the call to the business owner immediately after the call ends.
