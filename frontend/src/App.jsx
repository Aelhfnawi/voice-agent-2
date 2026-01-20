import { useState, useEffect, useCallback } from 'react'
import { LiveKitRoom, useRoomContext, useDataChannel } from '@livekit/components-react'
import '@livekit/components-styles'
import TranscriptViewer from './components/TranscriptViewer'
import ContextViewer from './components/ContextViewer'
import ChatInput from './components/ChatInput'
import './App.css'

// LiveKit configuration
const LIVEKIT_URL = 'wss://voice-agent-l13eclca.livekit.cloud'

// Generated Token (valid for 6 hours)
// In production, fetch this from a backend API
const HARDCODED_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJuYW1lIjoiRGVtbyBVc2VyIiwidmlkZW8iOnsicm9vbUpvaW4iOnRydWUsInJvb20iOiJkZW1vLXJvb20iLCJjYW5QdWJsaXNoIjp0cnVlLCJjYW5TdWJzY3JpYmUiOnRydWUsImNhblB1Ymxpc2hEYXRhIjp0cnVlfSwic3ViIjoidXNlci1kZW1vIiwiaXNzIjoiQVBJUXo0MzZCWWI5S2dUIiwibmJmIjoxNzY4OTA5MDE4LCJleHAiOjE3Njg5MzA2MTh9.SXWANijY9GUDtItwyNl5hkyWQLKa2ej66SN00dhvLJw"

// Room component (inside LiveKitRoom context)
function RoomContent({ onTranscript, onContext }) {
    const room = useRoomContext()

    // Listen for data messages from agent
    useDataChannel((message) => {
        try {
            const data = JSON.parse(new TextDecoder().decode(message.payload))

            if (data.type === 'rag_context') {
                onTranscript({
                    role: 'user',
                    text: data.transcript,
                    timestamp: new Date()
                })
                onContext(data.retrieved_docs)
            } else if (data.type === 'agent_text') {
                onTranscript({
                    role: 'assistant',
                    text: data.text,
                    timestamp: new Date()
                })
            }
        } catch (e) {
            console.error('Error parsing data message:', e)
        }
    })

    const handleSendMessage = async (text) => {
        if (!room) return;

        // Optimistic update? No, let's wait for agent to echo/respond or just rely on RAG context update
        // Actually, for better UX, we should show user message immediately.
        // But the RAG context message usually contains the transcript, so we might duplicate.
        // Let's rely on the 'rag_context' packet to show the user message to avoid duplication,
        // OR handle it here and ignore 'rag_context' transcript if we already showed it.
        // For simplicity, let's just send it and wait for 'rag_context' which drives the UI updates currently.

        try {
            const payload = JSON.stringify({
                type: 'chat_message',
                message: text
            });
            await room.localParticipant.publishData(
                new TextEncoder().encode(payload),
                { reliable: true }
            );
        } catch (e) {
            console.error('Error sending message:', e);
        }
    };

    return (
        <div className="room-content">
            <div className="status">
                <div className="status-indicator connected"></div>
                <span>Connected to voice agent</span>
            </div>

            <div className="instructions">
                <h3>🎤 Speak or Type to the Agent</h3>
                <p>Ask questions about TechCorp's products, pricing, or services</p>
                <p className="hint">Try: "What are your business hours?" or "How much does VoiceAgent Pro cost?"</p>
            </div>

            <div className="chat-interface">
                <ChatInput onSendMessage={handleSendMessage} disabled={false} />
            </div>
        </div>
    )
}

function App() {
    const [isConnected, setIsConnected] = useState(false)
    const [token, setToken] = useState(HARDCODED_TOKEN) // Initialize with hardcoded token
    const [roomName, setRoomName] = useState('demo-room') // Hardcode room name
    const [transcripts, setTranscripts] = useState([])
    const [ragContext, setRagContext] = useState([])

    const handleConnect = async () => {
        try {
            setIsConnected(true)
        } catch (error) {
            console.error('Error connecting:', error)
            alert('Failed to connect. Check console for details.')
        }
    }

    const handleDisconnect = () => {
        setIsConnected(false)
        setToken(null)
        setRoomName('')
        setTranscripts([])
        setRagContext([])
    }

    const handleTranscript = useCallback((transcript) => {
        setTranscripts(prev => [...prev, transcript])
    }, [])

    const handleContext = useCallback((context) => {
        setRagContext(context)
    }, [])

    return (
        <div className="app">
            <header className="app-header">
                <h1>🎙️ TechCorp Voice Agent</h1>
                <p className="subtitle">Powered by LiveKit + Gemini Live API + RAG</p>
            </header>

            <main className="app-main">
                {!isConnected ? (
                    <div className="connect-screen">
                        <div className="connect-card">
                            <h2>Welcome to TechCorp Voice Agent Demo</h2>
                            <p>This is a real-time voice agent powered by:</p>
                            <ul className="tech-list">
                                <li>✅ LiveKit for real-time communication</li>
                                <li>✅ Google Gemini Live API for voice AI</li>
                                <li>✅ RAG with Gemini embeddings</li>
                            </ul>
                            <button className="connect-button" onClick={handleConnect}>
                                🎤 Start Voice Session
                            </button>
                            <p className="note">
                                <strong>Note:</strong> This is a demo for a technical interview assignment.
                                Built in ~24 hours to demonstrate architecture understanding.
                            </p>
                        </div>
                    </div>
                ) : (
                    <LiveKitRoom
                        serverUrl={LIVEKIT_URL}
                        token={token}
                        connect={true}
                        audio={true}
                        video={false}
                        className="livekit-room"
                    >
                        <div className="session-container">
                            <div className="session-header">
                                <h3>Room: {roomName}</h3>
                                <button className="disconnect-button" onClick={handleDisconnect}>
                                    Disconnect
                                </button>
                            </div>

                            <RoomContent
                                onTranscript={handleTranscript}
                                onContext={handleContext}
                            />

                            <div className="panels">
                                <div className="panel">
                                    <h3>💬 Conversation</h3>
                                    <TranscriptViewer transcripts={transcripts} />
                                </div>

                                <div className="panel">
                                    <h3>📚 Retrieved Context (RAG)</h3>
                                    <ContextViewer context={ragContext} />
                                </div>
                            </div>
                        </div>
                    </LiveKitRoom>
                )}
            </main>

            <footer className="app-footer">
                <p>Interview Assignment Demo • Not Production Software</p>
            </footer>
        </div>
    )
}

export default App
