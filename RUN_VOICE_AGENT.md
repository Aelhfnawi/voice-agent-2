# How to Run as Voice Agent

This mode runs the full real-time voice agent using Gemini Live API (`gemini-2.0-flash-exp`).

## Prerequisites

1.  **LiveKit URL & Keys**: Sign up at [livekit.io](https://livekit.io).
2.  **Gemini API Key**: Get an API key from [Google AI Studio](https://aistudio.google.com/).

## Setup

1.  **Frontend Setup**:
    ```bash
    cd frontend
    npm install
    ```

2.  **Backend Setup**:
    ```bash
    cd backend
    # Create valid .env file
    cp .env.template .env
    # Install dependencies
    pip install -r requirements.txt
    ```

3.  **Configure `.env`**:
    Open `backend/.env` and fill in your keys:
    ```ini
    LIVEKIT_URL=wss://...
    LIVEKIT_API_KEY=...
    LIVEKIT_API_SECRET=...
    GEMINI_API_KEY=...
    # TEXT_ONLY=false  <-- Ensure this is commented out or set to false
    ```

## Running the Voice Agent

1.  **Start Backend**:
    ```bash
    cd backend
    python agent.py start
    ```
    You should see: `Initializing Gemini Live session...`

2.  **Start Frontend**:
    ```bash
    cd frontend
    npm run dev
    ```

3.  **Talk**:
    - Open the browser.
    - Click "Start Voice Session".
    - Speak to the agent! (Text chat also works in this mode).
