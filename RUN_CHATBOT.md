# How to Run as Chat Bot (Text Only)

This mode runs the agent as a text-based chat bot. It uses the standard Gemini API (`gemini-1.5-flash`), which is more resilient and does not consume "Live" API quota.

## Prerequisites

1.  **LiveKit URL & Keys**: You still need a LiveKit project for real-time connection.
    - Sign up at [livekit.io](https://livekit.io) and create a project.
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
    TEXT_ONLY=true
    ```
    **Important**: Set `TEXT_ONLY=true` to disable the voice agent features.

## Running the Chat Bot

1.  **Start Backend**:
    ```bash
    cd backend
    python agent.py start
    ```
    You should see: `TEXT_ONLY mode enabled. Skipping Gemini Live session.`

2.  **Start Frontend**:
    ```bash
    cd frontend
    npm run dev
    ```

3.  **Chat**:
    - Open the browser (e.g., `http://localhost:5173`).
    - Click "Start Voice Session" (this connects you to the room).
    - Use the **Chat Input** box to type messages.
    - The agent will search the knowledge base (RAG) and reply with text.
