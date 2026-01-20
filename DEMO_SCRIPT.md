# Demo Script: RAG-Enhanced Voice Agent

This document provides example interactions that demonstrate how RAG meaningfully changes the agent's responses.

---

## 🎯 Purpose

Show that the agent:
1. Retrieves relevant context from the knowledge base
2. Uses that context to provide accurate, grounded responses
3. Avoids hallucination by relying on retrieved information

---

## 📋 Example Interactions

### Example 1: Business Hours Query

**User asks:** "What are your business hours?"

#### Without RAG (Generic Response)
```
Agent: "I don't have specific information about business hours. 
You should check the company website or contact support."
```

#### With RAG (Grounded Response)

**Retrieved Context:**
```
Rank #1 (Score: 0.89)
Category: General
Q: What are your business hours?
A: Our support team is available Monday through Friday, 9:00 AM 
   to 6:00 PM Eastern Standard Time (EST). For enterprise customers, 
   we offer 24/7 premium support with guaranteed response times.
```

**Agent Response:**
```
Agent: "Our support team is available Monday through Friday, 
9 AM to 6 PM Eastern Time. If you're an enterprise customer, 
we also offer 24/7 premium support with guaranteed response times."
```

**✅ RAG Impact:** Agent provides specific, accurate hours instead of deflecting.

---

### Example 2: Pricing Query

**User asks:** "How much does VoiceAgent Pro cost?"

#### Without RAG
```
Agent: "Pricing varies depending on your needs. I'd recommend 
contacting our sales team for a quote."
```

#### With RAG

**Retrieved Context:**
```
Rank #1 (Score: 0.92)
Category: Pricing
Q: How much does VoiceAgent Pro cost?
A: VoiceAgent Pro pricing starts at $299/month for the Starter plan 
   (up to 1,000 minutes), $999/month for Professional (up to 10,000 
   minutes), and custom Enterprise pricing for unlimited usage. All 
   plans include API access, analytics, and email support.
```

**Agent Response:**
```
Agent: "VoiceAgent Pro starts at $299 per month for the Starter plan, 
which includes up to 1,000 minutes. The Professional plan is $999 per 
month with up to 10,000 minutes. For unlimited usage, we have custom 
Enterprise pricing. All plans include API access, analytics, and email 
support."
```

**✅ RAG Impact:** Agent provides detailed pricing tiers instead of generic deflection.

---

### Example 3: Technical Specifications

**User asks:** "What AI models do you use?"

#### Without RAG
```
Agent: "We use advanced AI models for natural language processing 
and speech recognition."
```

#### With RAG

**Retrieved Context:**
```
Rank #1 (Score: 0.88)
Category: Technical
Q: What AI models power VoiceAgent Pro?
A: We use Google Gemini 2.0 for natural language understanding and 
   generation, with support for multimodal inputs. For speech 
   recognition and synthesis, we leverage Gemini Live API for direct 
   audio-to-audio processing, eliminating traditional STT/TTS pipelines.
```

**Agent Response:**
```
Agent: "We use Google Gemini 2.0 for natural language understanding 
and generation. For speech recognition and synthesis, we use the 
Gemini Live API, which allows direct audio-to-audio processing 
without traditional speech-to-text and text-to-speech pipelines."
```

**✅ RAG Impact:** Agent provides specific model names and technical details.

---

### Example 4: Security Question

**User asks:** "Is my data secure?"

#### Without RAG
```
Agent: "Yes, we take security seriously and use industry-standard 
encryption."
```

#### With RAG

**Retrieved Context:**
```
Rank #1 (Score: 0.91)
Category: Security
Q: Is my data secure?
A: Yes. All data is encrypted in transit (TLS 1.3) and at rest 
   (AES-256). We are SOC 2 Type II certified, GDPR compliant, and 
   HIPAA compliant for healthcare customers. Audio data is not stored 
   unless explicitly enabled for analytics.
```

**Agent Response:**
```
Agent: "Absolutely. All data is encrypted in transit using TLS 1.3 
and at rest with AES-256 encryption. We're SOC 2 Type II certified, 
GDPR compliant, and HIPAA compliant for healthcare customers. Audio 
data isn't stored unless you explicitly enable it for analytics."
```

**✅ RAG Impact:** Agent provides specific compliance certifications and encryption standards.

---

### Example 5: Free Trial Question

**User asks:** "Do you have a free trial?"

#### Without RAG
```
Agent: "Yes, we offer a free trial. You can sign up on our website."
```

#### With RAG

**Retrieved Context:**
```
Rank #1 (Score: 0.94)
Category: Pricing
Q: Do you offer a free trial?
A: Yes! We offer a 14-day free trial with full access to all 
   VoiceAgent Pro features, including 500 free minutes. No credit 
   card required to start. You can upgrade or cancel anytime during 
   or after the trial period.
```

**Agent Response:**
```
Agent: "Yes! We offer a 14-day free trial with full access to all 
VoiceAgent Pro features, including 500 free minutes. No credit card 
required to start, and you can upgrade or cancel anytime."
```

**✅ RAG Impact:** Agent provides specific trial duration, features, and terms.

---

### Example 6: Multi-Context Retrieval

**User asks:** "Tell me about your product and pricing"

**Retrieved Context:**
```
Rank #1 (Score: 0.85)
Category: Products
Q: What is VoiceAgent Pro?
A: VoiceAgent Pro is our flagship real-time voice AI platform...

Rank #2 (Score: 0.83)
Category: Pricing
Q: How much does VoiceAgent Pro cost?
A: VoiceAgent Pro pricing starts at $299/month...

Rank #3 (Score: 0.79)
Category: Features
Q: What are common use cases for VoiceAgent Pro?
A: Popular use cases include customer service automation...
```

**Agent Response:**
```
Agent: "VoiceAgent Pro is our flagship real-time voice AI platform 
that uses advanced speech recognition and natural language 
understanding. Pricing starts at $299 per month for the Starter plan. 
Common use cases include customer service automation, appointment 
scheduling, and technical support."
```

**✅ RAG Impact:** Agent synthesizes information from multiple retrieved documents.

---

## 🔍 How to Verify RAG is Working

### In the UI

1. **Ask a question** from the examples above
2. **Check the "Retrieved Context (RAG)" panel**:
   - Should show 3 retrieved documents
   - Each with category, question, answer, and relevance score
   - Top result should have high score (>0.80)
3. **Listen to the agent's response**:
   - Should include specific details from retrieved context
   - Should NOT be generic or deflecting

### In the Backend Logs

When you ask a question, you should see:

```
[USER TRANSCRIPT]: What are your business hours?

[RAG RETRIEVED 3 documents]
  - [General] What are your business hours?... (score: 0.892)
  - [Support] How do I get technical support?... (score: 0.654)
  - [General] What is TechCorp?... (score: 0.621)
```

---

## 🎬 Recommended Demo Flow

1. **Start with a simple question**
   - "What are your business hours?"
   - Shows basic RAG retrieval

2. **Ask about pricing**
   - "How much does it cost?"
   - Demonstrates specific numerical data retrieval

3. **Ask a technical question**
   - "What AI models do you use?"
   - Shows technical detail grounding

4. **Ask about security**
   - "Is my data secure?"
   - Demonstrates compliance information retrieval

5. **Ask a question NOT in the knowledge base**
   - "What's the weather today?"
   - Agent should gracefully say it doesn't have that information

---

## 📊 Success Criteria

The demo is successful if:

✅ Retrieved context appears in UI for each question  
✅ Agent responses include specific details from FAQs  
✅ Responses are accurate and grounded (not hallucinated)  
✅ Relevance scores are high for correct retrievals (>0.75)  
✅ Agent gracefully handles out-of-domain questions

---

## 🚨 Common Issues

### Low Relevance Scores
- Check that embeddings were generated correctly
- Verify query is related to FAQ topics
- Try rephrasing the question

### No Context Retrieved
- Check backend logs for RAG errors
- Verify `GEMINI_API_KEY` is set
- Test RAG independently: `python -c "from rag import test_rag; test_rag()"`

### Agent Ignores Context
- This is a Gemini behavior issue
- Try making the system instruction more explicit
- In production, would fine-tune or use stronger prompting

---

## 💡 Interview Talking Points

When demonstrating this to interviewers, emphasize:

1. **RAG Visibility**: "Notice how the UI shows exactly what was retrieved and the relevance scores"

2. **Grounding**: "The agent's response uses specific details from the retrieved FAQs, not generic knowledge"

3. **Trade-offs**: "I used simple cosine similarity for the demo. In production, I'd use hybrid search with BM25 + semantic + reranking"

4. **Scalability**: "The in-memory vector store works for 30 FAQs. For production, I'd use Pinecone or Weaviate"

5. **Evaluation**: "To measure RAG quality, I'd track retrieval precision/recall and response accuracy against ground truth"

---

## 🎓 Further Improvements

Given more time, I would:

- **Add reranking** (cross-encoder model for better relevance)
- **Implement hybrid search** (BM25 + semantic)
- **Add conversation history** (context window management)
- **Implement caching** (cache embeddings and frequent queries)
- **Add evaluation metrics** (retrieval precision, answer accuracy)
- **Support multi-turn conversations** (reference resolution, context tracking)
