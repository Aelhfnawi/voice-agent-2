import './ContextViewer.css'

function ContextViewer({ context }) {
    if (!context || context.length === 0) {
        return (
            <div className="context-viewer empty">
                <p className="empty-message">No context retrieved yet</p>
                <p className="empty-hint">
                    When you ask a question, relevant information from the knowledge base will appear here
                </p>
            </div>
        )
    }

    return (
        <div className="context-viewer">
            <div className="context-info">
                <span className="context-count">
                    {context.length} relevant document{context.length !== 1 ? 's' : ''} retrieved
                </span>
            </div>

            <div className="context-list">
                {context.map((doc, index) => (
                    <div key={index} className="context-item">
                        <div className="context-header">
                            <span className="rank-badge">#{doc.rank}</span>
                            <span className="category-badge">{doc.category}</span>
                            <span className="score-badge">
                                {(doc.score * 100).toFixed(1)}% match
                            </span>
                        </div>

                        <div className="context-question">
                            <strong>Q:</strong> {doc.question}
                        </div>

                        <div className="context-answer">
                            <strong>A:</strong> {doc.answer}
                        </div>
                    </div>
                ))}
            </div>
        </div>
    )
}

export default ContextViewer
