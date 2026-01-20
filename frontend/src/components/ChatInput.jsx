import React, { useState } from 'react';

function ChatInput({ onSendMessage, disabled }) {
    const [message, setMessage] = useState('');

    const handleSubmit = (e) => {
        e.preventDefault();
        if (message.trim() && !disabled) {
            onSendMessage(message);
            setMessage('');
        }
    };

    return (
        <form className="chat-input-form" onSubmit={handleSubmit}>
            <input
                type="text"
                value={message}
                onChange={(e) => setMessage(e.target.value)}
                placeholder="Type a message independently of voice..."
                disabled={disabled}
                className="chat-input"
            />
            <button type="submit" disabled={!message.trim() || disabled} className="chat-submit-button">
                ➤
            </button>
        </form>
    );
}

export default ChatInput;
