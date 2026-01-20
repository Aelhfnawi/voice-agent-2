# LiveKit Voice Agent with Gemini Live API + RAG

> **Interview Assignment Demo** • Built in ~24 hours to demonstrate real-time voice AI architecture

A fully functional voice agent that combines **LiveKit** for real-time communication, **Google Gemini Live API** for direct audio-to-audio processing, and **RAG** (Retrieval-Augmented Generation) for knowledge-grounded responses.

---

## 🎯 What This Demonstrates

This project showcases:

✅ **Real-time voice interaction** (audio in → audio out)  
✅ **LiveKit Agents** framework understanding  
✅ **Gemini Live API** integration (no traditional STT→LLM→TTS pipeline)  
✅ **Functional RAG** with Gemini embeddings and vector search  
✅ **Clean system architecture** with clear separation of concerns  
✅ **Interview-ready code** with explanatory comments and documentation

---

## 🏗️ Architecture

```
┌──────────────────────────────────────────────────────────┐
│                   React Frontend                          │
│  • LiveKit React SDK for room connection                 │
│  • Real-time audio streaming                             │
│  • Live transcript display                               │
│  • Retrieved RAG context viewer                          │
└─────────────────┬────────────────────────────────────────┘
                  │
                  │ WebSocket (LiveKit protocol)
                  ↓
┌──────────────────────────────────────────────────────────┐
│              LiveKit Cloud Server                         │
│         wss://voice-agent-l13eclca.livekit.cloud         │
└─────────────────┬────────────────────────────────────────┘
                  │
                  │ Room events & audio tracks
                  ↓
┌──────────────────────────────────────────────────────────┐
│            Python LiveKit Agent (Backend)                 │
│                                                            │
│  Workflow:                                                 │
│  1. Join LiveKit room when user connects                  │
│  2. Subscribe to user's audio track                       │
│  3. Stream audio → Gemini Live API                        │
│  4. Extract user transcript from Gemini                   │
│  5. Perform RAG retrieval on transcript                   │
│  6. Inject retrieved context into Gemini prompt           │
│  7. Receive audio response from Gemini                    │
│  8. Publish audio back to LiveKit room                    │
│  9. Send transcript + context metadata to frontend        │
│                                                            │
│  Components:                                               │
│  ├─ RAG Module (rag.py)                                   │
│  │  ├─ Gemini text-embedding-004                         │
│  │  ├─ In-memory numpy vector store                      │
│  │  └─ 30 company FAQ documents                          │
│  │                                                         │
│  ├─ Gemini Live Integration (gemini_live.py)             │
│  │  ├─ Bidirectional audio streaming                     │
│  │  ├─ Real-time transcript extraction                   │
│  │  └─ Dynamic context injection                         │
│  │                                                         │
│  └─ LiveKit Agent (agent.py)                             │
│     └─ Orchestrates RAG + Gemini + LiveKit               │
└──────────────────────────────────────────────────────────┘
```

### How It Works

1. **User joins** the React frontend and connects to a LiveKit room
2. **Agent automatically joins** the same room (triggered by LiveKit webhook)
3. **User speaks** → Audio streamed to agent via LiveKit
4. **Agent processes audio** through Gemini Live API
5. **Gemini transcribes** user speech in real-time
6. **RAG retrieval** finds relevant FAQ documents using Gemini embeddings
7. **Context injection** updates Gemini's system prompt with retrieved info
8. **Gemini responds** with audio based on grounded knowledge
9. **Frontend displays** transcript + retrieved context for transparency

---

## 📁 Project Structure

```
voice-agent-task/
├── backend/
│   ├── agent.py                 # Main LiveKit agent entry point
│   ├── rag.py                   # RAG system (embeddings + vector store)
│   ├── gemini_live.py           # Gemini Live API integration
│   ├── knowledge_base/
│   │   ├── __init__.py
│   │   └── faqs.py              # 30 sample FAQ documents
│   ├── requirements.txt         # Python dependencies
│   ├── .env                     # Environment variables (gitignored)
│   └── .env.example             # Template for .env
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx              # Main application component
│   │   ├── App.css              # Application styles
│   │   ├── components/
│   │   │   ├── TranscriptViewer.jsx    # Conversation display
│   │   │   ├── TranscriptViewer.css
│   │   │   ├── ContextViewer.jsx       # RAG context display
│   │   │   └── ContextViewer.css
│   │   ├── main.jsx             # React entry point
│   │   └── index.css            # Global styles
│   ├── package.json             # Node dependencies
│   ├── vite.config.js           # Vite configuration
│   └── index.html               # HTML entry point
│
├── README.md                    # This file
├── DEMO_SCRIPT.md               # Example interactions
└── .gitignore
```

---

## 🚀 Setup Instructions

### Prerequisites

- **Python 3.10+**
- **Node.js 18+** (LTS)
- **LiveKit account** (or self-hosted LiveKit server)
- **Google Gemini API key**

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Mac/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   # Copy template
   cp .env.example .env
   
   # Edit .env with your credentials
   # LIVEKIT_URL, LIVEKIT_API_KEY, LIVEKIT_API_SECRET, GEMINI_API_KEY
   ```

5. **Test RAG system (optional)**
   ```bash
   python -c "from rag import test_rag; test_rag()"
   ```

6. **Start the agent**
   ```bash
   python agent.py start
   ```
   
   You should see:
   ```
   Building vector store with 30 documents...
   Vector store ready!
   Agent worker started
   ```

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm run dev
   ```
   
   Frontend will be available at `http://localhost:3000`

---

## 🎮 Usage

1. **Start the backend agent** (see Backend Setup step 6)
2. **Open the frontend** in your browser (`http://localhost:3000`)
3. **Click "Start Voice Session"** to connect to LiveKit
4. **Allow microphone access** when prompted
5. **Speak your question** (e.g., "What are your business hours?")
6. **Watch the magic happen**:
   - Your transcript appears in the "Conversation" panel
   - Retrieved context appears in the "RAG" panel
   - Agent responds with audio based on the knowledge base

### Example Questions to Try

- "What are your business hours?"
- "How much does VoiceAgent Pro cost?"
- "What AI models do you use?"
- "Is my data secure?"
- "Do you offer a free trial?"

See [DEMO_SCRIPT.md](DEMO_SCRIPT.md) for detailed example interactions.

---

## 🔑 Environment Variables

### Backend (.env)

```bash
# LiveKit Configuration
LIVEKIT_URL=wss://your-project.livekit.cloud
LIVEKIT_API_KEY=your_api_key
LIVEKIT_API_SECRET=your_api_secret

# Google Gemini API
GEMINI_API_KEY=your_gemini_api_key

# Optional: Google Cloud credentials for STT/TTS fallback
# GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account.json
```

### Frontend

> **Note**: In this demo, credentials are hardcoded in `App.jsx` for simplicity.  
> **In production**, the frontend should call a backend API to generate access tokens securely.

---

## ⚡ How RAG Works

### 1. Knowledge Base
- 30 FAQ documents covering products, pricing, support, technical details
- Located in `backend/knowledge_base/faqs.py`

### 2. Embedding Generation
- Uses Gemini `text-embedding-004` model
- Each FAQ is embedded as: `"Question: {q}\nAnswer: {a}"`
- Embeddings generated once at agent startup

### 3. Retrieval Process
1. User speaks a question
2. Question is transcribed by Gemini Live API
3. Question is embedded using the same model
4. Cosine similarity computed against all FAQ embeddings
5. Top 3 most relevant FAQs retrieved

### 4. Context Injection
- Retrieved FAQs formatted into a context string
- Injected into Gemini's system instruction
- Gemini uses this context to answer the question

### 5. Demonstrable Impact
See [DEMO_SCRIPT.md](DEMO_SCRIPT.md) for examples where RAG changes the response.

---

## ⏱️ Time-Constraint Trade-offs

> **Given the ~24-hour timeframe, I made intentional simplifications to maximize signal to interviewers.**

### What Was Simplified

| Feature | Demo Implementation | Production Requirement |
|---------|---------------------|------------------------|
| **Vector Store** | In-memory numpy array | Persistent DB (Pinecone, Weaviate, etc.) |
| **Ranking** | Simple cosine similarity | BM25, reranking, hybrid search |
| **Authentication** | None | User auth + token generation API |
| **Conversation History** | Stateless (no memory) | Session management with context window |
| **Error Handling** | Basic logging | Robust retry logic, fallbacks, monitoring |
| **Testing** | Manual only | Unit tests, integration tests, E2E tests |
| **Deployment** | Local development | Docker, Kubernetes, CI/CD |
| **Audio Handling** | Basic format conversion | Advanced audio processing, noise reduction |
| **Scalability** | Single agent instance | Worker pool, load balancing |
| **UI Polish** | Clean but minimal | UX refinement, accessibility, mobile optimization |

### What Was Emphasized

✅ **Clear architecture** - Easy to understand in 5 minutes  
✅ **Working end-to-end demo** - All components functional  
✅ **RAG visibility** - UI makes retrieval obvious and demonstrable  
✅ **Code clarity** - Comments explain design decisions  
✅ **Interview-friendly docs** - This README and DEMO_SCRIPT.md

---

## 🏭 Production Considerations

If I had more time (or this were a production system), here's what would change:

### Backend
- **Persistent vector store** (Pinecone, Weaviate, or Qdrant)
- **Advanced ranking** (BM25 + semantic hybrid search, reranking)
- **Conversation memory** (session management, context window)
- **Robust error handling** (exponential backoff, circuit breakers)
- **Monitoring & logging** (structured logs, metrics, tracing)
- **Automated tests** (pytest for RAG, agent, integration)
- **Scalability** (worker pool, horizontal scaling)

### Frontend
- **Backend token generation** (secure API endpoint)
- **User authentication** (OAuth, JWT)
- **Better UX** (loading states, error messages, reconnection)
- **Accessibility** (ARIA labels, keyboard navigation)
- **Mobile optimization** (responsive design, touch interactions)
- **Analytics** (user behavior tracking, A/B testing)

### Infrastructure
- **Containerization** (Docker, Docker Compose)
- **Orchestration** (Kubernetes, Helm charts)
- **CI/CD** (GitHub Actions, automated testing & deployment)
- **Monitoring** (Prometheus, Grafana, Sentry)
- **Security** (secrets management, rate limiting, CORS)

---

## 🧪 Testing

### Manual Testing

1. **RAG Retrieval Test**
   ```bash
   cd backend
   python -c "from rag import test_rag; test_rag()"
   ```
   
   Expected output: Top 2 relevant FAQs for each test query

2. **Gemini Live Test** (optional)
   ```bash
   python -c "import asyncio; from gemini_live import test_gemini_live; asyncio.run(test_gemini_live())"
   ```

3. **End-to-End Test**
   - Start backend agent
   - Open frontend
   - Join room
   - Ask: "What are your business hours?"
   - Verify:
     - ✅ Transcript appears
     - ✅ Retrieved context shows business hours FAQ
     - ✅ Agent responds with specific hours (not generic)

### Automated Testing

> **Intentionally omitted** due to time constraints.  
> In production, would include:
> - Unit tests for RAG retrieval accuracy
> - Integration tests for agent workflow
> - E2E tests with mock LiveKit rooms

---

## 🐛 Troubleshooting

### Agent won't start
- Check `.env` file has all required variables
- Verify Python 3.10+ is installed
- Ensure all dependencies installed: `pip install -r requirements.txt`

### Frontend can't connect
- Verify backend agent is running
- Check browser console for errors
- Ensure microphone permissions granted

### No audio output
- Check browser audio permissions
- Verify LiveKit room connection (green status indicator)
- Check agent logs for Gemini API errors

### RAG not working
- Verify `GEMINI_API_KEY` is set correctly
- Check agent logs for embedding generation errors
- Test RAG independently (see Testing section)

---

## 📚 Key Technologies

- **[LiveKit](https://livekit.io/)** - Real-time communication platform
- **[LiveKit Agents](https://docs.livekit.io/agents/)** - Framework for building AI agents
- **[Google Gemini Live API](https://ai.google.dev/gemini-api/docs/live)** - Multimodal AI with audio streaming
- **[Gemini Embeddings](https://ai.google.dev/gemini-api/docs/embeddings)** - Text embedding model
- **[React](https://react.dev/)** - Frontend framework
- **[Vite](https://vitejs.dev/)** - Build tool
- **[NumPy](https://numpy.org/)** - Vector operations for RAG

---

## 📝 License

This is a demo project for a technical interview assignment. Not intended for production use.

---

## 👤 Author

Built as a time-boxed hiring assignment to demonstrate:
- Real-time voice AI architecture
- LiveKit Agents framework
- Gemini Live API integration
- RAG implementation
- System design thinking

**Time spent**: ~24 hours  
**Focus**: Signal to interviewers > perfection

---

## 🙏 Acknowledgments

- LiveKit team for excellent documentation
- Google for Gemini Live API preview access
- The interviewer for a challenging and fun assignment!
