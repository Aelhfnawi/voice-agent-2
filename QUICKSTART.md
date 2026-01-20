# Quick Start Guide

## Prerequisites Check

Before starting, ensure you have:
- [ ] Python 3.10 or higher installed
- [ ] Node.js 18 or higher installed
- [ ] Git installed (optional, for version control)

## 5-Minute Setup

### Step 1: Backend Setup (2 minutes)

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
# source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

**Note**: The `.env` file is already configured with your credentials.

### Step 2: Frontend Setup (2 minutes)

```bash
# Navigate to frontend (open new terminal)
cd frontend

# Install dependencies
npm install
```

### Step 3: Run the Application (1 minute)

**Terminal 1 - Backend:**
```bash
cd backend
venv\Scripts\activate  # If not already activated
python agent.py connect --room demo-room #python agent.py start # python agent.py dev for teting
```

Wait for: `"Vector store ready!"` and `"Agent worker started"`

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

Open browser to: `http://localhost:3000`

## First Test

1. Click **"Start Voice Session"**
2. Allow microphone access
3. Say: **"What are your business hours?"**
4. Watch for:
   - Your transcript in left panel
   - Retrieved context in right panel
   - Agent's audio response

### Text Chat Test
1. Type in the **Chat Box**: "What is your pricing?"
2. Verify response appears in conversation panel
3. Verify RAG context updates


## Troubleshooting

### Backend won't start
- Check Python version: `python --version` (should be 3.10+)
- Verify virtual environment is activated
- Check `.env` file exists in backend folder

### Frontend won't start
- Check Node version: `node --version` (should be 18+)
- Delete `node_modules` and run `npm install` again
- Check port 3000 is not in use

### No audio
- Check microphone permissions in browser
- Verify agent shows "connected" status
- Check browser console for errors

## Next Steps

- Read [README.md](README.md) for full documentation
- See [DEMO_SCRIPT.md](DEMO_SCRIPT.md) for example questions
- Review [walkthrough.md](walkthrough.md) for implementation details

## Quick Test Commands

Test RAG independently:
```bash
python test_rag_simple.py
```

Check agent logs:
```bash
# Backend terminal will show:
# - RAG retrieval results
# - Gemini API interactions
# - LiveKit room events
```

---

**Need help?** Check the Troubleshooting section in README.md
