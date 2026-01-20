"""
Gemini Live API Integration for Real-time Voice
Handles bidirectional audio streaming with Gemini 2.0

Time-crunch decisions:
- Basic reconnection logic (no exponential backoff)
- Minimal audio buffering
- Simplified error handling (log and continue)
"""

import asyncio
import base64
import json
from typing import Optional, Callable, Dict, Any
from google import genai
from google.genai import types


class GeminiLiveSession:
    """
    Manages a Gemini Live API session for real-time audio interaction
    """
    
    def __init__(
        self,
        api_key: str,
        model: str = "models/gemini-2.0-flash-exp",
        system_instruction: str = None
    ):
        """
        Initialize Gemini Live session
        
        Args:
            api_key: Google Gemini API key
            model: Gemini model to use
            system_instruction: System prompt for the agent
        """
        self.api_key = api_key
        self.model = model
        self.system_instruction = system_instruction or self._default_system_instruction()
        
        # Configure Gemini
        # genai.configure(api_key=api_key)  # Not needed for new SDK
        self.client = genai.Client(api_key=api_key)
        
        # Session state
        self.session = None
        self._session_ctx = None
        self.is_active = False
        
        # Callbacks
        self.on_transcript: Optional[Callable[[str, str], None]] = None  # (role, text)
        self.on_audio: Optional[Callable[[bytes], None]] = None
        self.on_error: Optional[Callable[[Exception], None]] = None
    
    def _default_system_instruction(self) -> str:
        """Default system instruction for the voice agent"""
        return """You are a helpful voice assistant for TechCorp, a company that provides AI-powered voice solutions.

Your role:
- Answer questions about TechCorp's products, pricing, and services
- Be concise and natural in your responses (this is voice, not text)
- Use the provided knowledge base context when available
- If you don't know something, admit it honestly
- Keep responses under 30 seconds when possible

Conversation style:
- Friendly and professional
- Natural speech patterns (use contractions, casual language)
- Avoid overly formal or robotic responses
"""
    
    def update_system_instruction(self, context: str):
        """
        Update system instruction with RAG context
        
        Args:
            context: Retrieved context from RAG system
        """
        self.system_instruction = f"""{self._default_system_instruction()}

IMPORTANT: Use the following retrieved information to answer the user's question:

{context}

Base your response on this information when relevant.
"""
    
    async def start_session(self):
        """
        Start a new Gemini Live session
        
        Note: In production, we'd implement proper reconnection logic with exponential backoff.
        For the demo, we keep it simple.
        """
        try:
            # Create live session configuration
            config = types.LiveConnectConfig(
                response_modalities=["AUDIO"],
                speech_config=types.SpeechConfig(
                    voice_config=types.VoiceConfig(
                        prebuilt_voice_config=types.PrebuiltVoiceConfig(
                            voice_name="Aoede"  # Natural-sounding voice
                        )
                    )
                )
            )
            
            # Start session (manually enter context manager)
            self._session_ctx = self.client.aio.live.connect(
                model=self.model,
                config=config
            )
            self.session = await self._session_ctx.__aenter__()
            
            # Send system instruction
            await self.session.send(
                types.LiveClientContent(
                    turns=[
                        types.Turn(
                            role="user",
                            parts=[types.Part(text=self.system_instruction)]
                        )
                    ],
                    turn_complete=True
                )
            )
            
            self.is_active = True
            print("Gemini Live session started")
            
        except Exception as e:
            print(f"Error starting Gemini Live session: {e}")
            if self.on_error:
                self.on_error(e)
            raise
    
    async def send_audio(self, audio_data: bytes):
        """
        Send audio chunk to Gemini
        
        Args:
            audio_data: Raw audio bytes (PCM16, 16kHz, mono)
        """
        if not self.is_active or not self.session:
            print("Warning: Attempting to send audio to inactive session")
            return
        
        try:
            # Encode audio to base64
            audio_b64 = base64.b64encode(audio_data).decode('utf-8')
            
            # Send to Gemini
            await self.session.send(
                types.LiveClientContent(
                    turns=[
                        types.Turn(
                            role="user",
                            parts=[
                                types.Part(
                                    inline_data=types.Blob(
                                        mime_type="audio/pcm",
                                        data=audio_b64
                                    )
                                )
                            ]
                        )
                    ],
                    turn_complete=False  # Streaming audio
                )
            )
            
        except Exception as e:
            print(f"Error sending audio to Gemini: {e}")
            if self.on_error:
                self.on_error(e)
    
    async def send_text(self, text: str):
        """
        Send text message to Gemini (for testing or fallback)
        
        Args:
            text: Text message
        """
        if not self.is_active or not self.session:
            print("Warning: Attempting to send text to inactive session")
            return
        
        try:
            await self.session.send(
                types.LiveClientContent(
                    turns=[
                        types.Turn(
                            role="user",
                            parts=[types.Part(text=text)]
                        )
                    ],
                    turn_complete=True
                )
            )
            
        except Exception as e:
            print(f"Error sending text to Gemini: {e}")
            if self.on_error:
                self.on_error(e)
    
    async def receive_responses(self):
        """
        Receive and process responses from Gemini
        
        This runs in a loop, processing server messages and invoking callbacks.
        """
        if not self.session:
            print("No active session to receive from")
            return
        
        try:
            async for response in self.session.receive():
                await self._handle_response(response)
                
        except Exception as e:
            print(f"Error receiving from Gemini: {e}")
            if self.on_error:
                self.on_error(e)
    
    async def _handle_response(self, response: Any):
        """
        Handle a response from Gemini Live API
        
        Args:
            response: Response object from Gemini
        """
        try:
            # Handle server content (audio, text, etc.)
            if hasattr(response, 'server_content'):
                content = response.server_content
                
                # Check if it's a turn with parts
                if hasattr(content, 'model_turn') and content.model_turn:
                    for part in content.model_turn.parts:
                        # Handle text (transcript)
                        if hasattr(part, 'text') and part.text:
                            if self.on_transcript:
                                self.on_transcript("assistant", part.text)
                        
                        # Handle audio
                        if hasattr(part, 'inline_data') and part.inline_data:
                            audio_data = base64.b64decode(part.inline_data.data)
                            if self.on_audio:
                                self.on_audio(audio_data)
            
            # Handle tool calls (if we add function calling later)
            if hasattr(response, 'tool_call'):
                print(f"Tool call received: {response.tool_call}")
            
        except Exception as e:
            print(f"Error handling Gemini response: {e}")
            if self.on_error:
                self.on_error(e)
    
    async def end_turn(self):
        """Signal end of user's turn (stop speaking)"""
        if not self.is_active or not self.session:
            return
        
        try:
            await self.session.send(
                types.LiveClientContent(turn_complete=True)
            )
        except Exception as e:
            print(f"Error ending turn: {e}")
    
    async def close(self):
        """Close the Gemini Live session"""
        self.is_active = False
        
        if self.session:
            try:
                # await self.session.close() # Not needed with context manager
                if self._session_ctx:
                    await self._session_ctx.__aexit__(None, None, None)
                print("Gemini Live session closed")
            except Exception as e:
                print(f"Error closing session: {e}")
        
        self.session = None


# Test function
async def test_gemini_live():
    """
    Test Gemini Live API with text input
    Usage: python -c "import asyncio; from gemini_live import test_gemini_live; asyncio.run(test_gemini_live())"
    """
    import os
    
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("GEMINI_API_KEY not set")
        return
    
    session = GeminiLiveSession(api_key)
    
    # Set up callbacks
    def on_transcript(role, text):
        print(f"\n[{role.upper()}]: {text}")
    
    def on_audio(audio_data):
        print(f"[AUDIO] Received {len(audio_data)} bytes")
    
    def on_error(error):
        print(f"[ERROR]: {error}")
    
    session.on_transcript = on_transcript
    session.on_audio = on_audio
    session.on_error = on_error
    
    # Start session
    await session.start_session()
    
    # Send test message
    print("\nSending test message...")
    await session.send_text("Hello! What can you tell me about TechCorp?")
    
    # Receive responses for 10 seconds
    try:
        await asyncio.wait_for(session.receive_responses(), timeout=10.0)
    except asyncio.TimeoutError:
        print("\nTest completed")
    
    # Close session
    await session.close()


if __name__ == "__main__":
    asyncio.run(test_gemini_live())
