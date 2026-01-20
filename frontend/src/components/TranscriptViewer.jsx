import { useEffect, useRef } from 'react'
import './TranscriptViewer.css'

function TranscriptViewer({ transcripts }) {
    const containerRef = useRef(null)

    // Auto-scroll to bottom when new transcripts arrive
    useEffect(() => {
        if (containerRef.current) {
            containerRef.current.scrollTop = containerRef.current.scrollHeight
        }
    }, [transcripts])

    if (transcripts.length === 0) {
        return (
            <div className="transcript-viewer empty">
                <p className="empty-message">Waiting for conversation to start...</p>
                <p className="empty-hint">Speak into your microphone to begin</p>
            </div>
        )
    }

    return (
        <div className="transcript-viewer" ref={containerRef}>
            {transcripts.map((transcript, index) => (
                <div key={index} className={`transcript-message ${transcript.role}`}>
                    <div className="message-header">
                        <span className="role-badge">
                            {transcript.role === 'user' ? '👤 You' : '🤖 Agent'}
                        </span>
                        <span className="timestamp">
                            {transcript.timestamp?.toLocaleTimeString() || 'Now'}
                        </span>
                    </div>
                    <div className="message-text">{transcript.text}</div>
                </div>
            ))}
        </div>
    )
}

export default TranscriptViewer
