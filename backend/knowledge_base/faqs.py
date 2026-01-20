# Sample Company FAQ Knowledge Base
# This mock data demonstrates RAG retrieval for the interview assignment

faqs = [
    {
        "id": 1,
        "category": "General",
        "question": "What is TechCorp?",
        "answer": "TechCorp is a leading provider of cloud-based AI solutions, specializing in voice agents, natural language processing, and real-time communication platforms. Founded in 2020, we serve over 500 enterprise customers worldwide."
    },
    {
        "id": 2,
        "category": "General",
        "question": "What are your business hours?",
        "answer": "Our support team is available Monday through Friday, 9:00 AM to 6:00 PM Eastern Standard Time (EST). For enterprise customers, we offer 24/7 premium support with guaranteed response times."
    },
    {
        "id": 3,
        "category": "Products",
        "question": "What products does TechCorp offer?",
        "answer": "We offer three main products: VoiceAgent Pro (real-time voice AI), ChatBot Enterprise (text-based conversational AI), and Analytics Dashboard (conversation insights and metrics). All products integrate seamlessly with existing business systems."
    },
    {
        "id": 4,
        "category": "Products",
        "question": "What is VoiceAgent Pro?",
        "answer": "VoiceAgent Pro is our flagship real-time voice AI platform. It uses advanced speech recognition, natural language understanding, and neural text-to-speech to create human-like voice interactions. Built on LiveKit for ultra-low latency and powered by Google Gemini for intelligent responses."
    },
    {
        "id": 5,
        "category": "Pricing",
        "question": "How much does VoiceAgent Pro cost?",
        "answer": "VoiceAgent Pro pricing starts at $299/month for the Starter plan (up to 1,000 minutes), $999/month for Professional (up to 10,000 minutes), and custom Enterprise pricing for unlimited usage. All plans include API access, analytics, and email support."
    },
    {
        "id": 6,
        "category": "Pricing",
        "question": "Do you offer a free trial?",
        "answer": "Yes! We offer a 14-day free trial with full access to all VoiceAgent Pro features, including 500 free minutes. No credit card required to start. You can upgrade or cancel anytime during or after the trial period."
    },
    {
        "id": 7,
        "category": "Pricing",
        "question": "What payment methods do you accept?",
        "answer": "We accept all major credit cards (Visa, Mastercard, American Express, Discover), ACH bank transfers for enterprise customers, and annual invoicing for contracts over $10,000. All payments are processed securely through Stripe."
    },
    {
        "id": 8,
        "category": "Technical",
        "question": "What programming languages are supported?",
        "answer": "Our SDKs support Python, JavaScript/TypeScript, Java, Go, and Ruby. We also provide REST APIs and WebSocket connections for any language. Comprehensive documentation and code examples are available for all supported languages."
    },
    {
        "id": 9,
        "category": "Technical",
        "question": "What is the latency of VoiceAgent Pro?",
        "answer": "VoiceAgent Pro achieves end-to-end latency of 300-500ms in optimal conditions, thanks to LiveKit's real-time infrastructure and Gemini's streaming capabilities. This includes speech recognition, AI processing, and audio synthesis."
    },
    {
        "id": 10,
        "category": "Technical",
        "question": "Can I integrate VoiceAgent with my existing systems?",
        "answer": "Absolutely! VoiceAgent Pro integrates with popular platforms including Salesforce, Zendesk, Slack, Microsoft Teams, and custom CRMs via webhooks and REST APIs. We also support custom integrations through our Enterprise plan."
    },
    {
        "id": 11,
        "category": "Technical",
        "question": "What AI models power VoiceAgent Pro?",
        "answer": "We use Google Gemini 2.0 for natural language understanding and generation, with support for multimodal inputs. For speech recognition and synthesis, we leverage Gemini Live API for direct audio-to-audio processing, eliminating traditional STT/TTS pipelines."
    },
    {
        "id": 12,
        "category": "Support",
        "question": "How do I get technical support?",
        "answer": "Technical support is available via email (support@techcorp.ai), live chat in your dashboard, and phone for Enterprise customers. We also maintain extensive documentation, video tutorials, and an active community forum."
    },
    {
        "id": 13,
        "category": "Support",
        "question": "What is your SLA for support response times?",
        "answer": "Starter plan: 24-hour response time. Professional plan: 8-hour response time. Enterprise plan: 1-hour response time with 24/7 availability and dedicated support engineer. Critical issues are prioritized across all plans."
    },
    {
        "id": 14,
        "category": "Security",
        "question": "Is my data secure?",
        "answer": "Yes. All data is encrypted in transit (TLS 1.3) and at rest (AES-256). We are SOC 2 Type II certified, GDPR compliant, and HIPAA compliant for healthcare customers. Audio data is not stored unless explicitly enabled for analytics."
    },
    {
        "id": 15,
        "category": "Security",
        "question": "Where is data stored?",
        "answer": "Data is stored in Google Cloud Platform data centers. You can choose your region: US (us-central1), EU (europe-west1), or Asia (asia-southeast1). Enterprise customers can request private cloud or on-premises deployment."
    },
    {
        "id": 16,
        "category": "Features",
        "question": "Does VoiceAgent support multiple languages?",
        "answer": "Yes! VoiceAgent Pro supports 40+ languages including English, Spanish, French, German, Japanese, Chinese, Arabic, and Hindi. Language detection is automatic, and you can configure preferred languages per agent."
    },
    {
        "id": 17,
        "category": "Features",
        "question": "Can I customize the voice?",
        "answer": "Yes. You can choose from 20+ pre-built voices with different accents, genders, and speaking styles. Enterprise customers can create custom voice clones using our voice synthesis API with as little as 30 minutes of training audio."
    },
    {
        "id": 18,
        "category": "Features",
        "question": "Does it support real-time interruptions?",
        "answer": "Yes! VoiceAgent Pro supports natural conversation flow with barge-in capabilities. Users can interrupt the agent mid-sentence, just like human conversations. The agent intelligently handles context switching and clarifications."
    },
    {
        "id": 19,
        "category": "Use Cases",
        "question": "What are common use cases for VoiceAgent Pro?",
        "answer": "Popular use cases include: customer service automation, appointment scheduling, order status inquiries, technical support triage, lead qualification, survey collection, and voice-enabled search. We have customers in healthcare, retail, finance, and education."
    },
    {
        "id": 20,
        "category": "Use Cases",
        "question": "Can it handle complex conversations?",
        "answer": "Yes. VoiceAgent Pro uses advanced context management and can handle multi-turn conversations, follow-up questions, and complex decision trees. You can configure custom conversation flows and integrate with your business logic via webhooks."
    },
    {
        "id": 21,
        "category": "Getting Started",
        "question": "How do I get started?",
        "answer": "Getting started is easy: 1) Sign up for a free trial at techcorp.ai/signup, 2) Get your API keys from the dashboard, 3) Follow our quickstart guide to deploy your first agent in under 10 minutes, 4) Customize and integrate with your systems."
    },
    {
        "id": 22,
        "category": "Getting Started",
        "question": "Do I need coding experience?",
        "answer": "Not necessarily! We offer a no-code visual builder for simple agents. For advanced customization and integrations, basic programming knowledge is helpful. Our documentation includes copy-paste examples for common scenarios."
    },
    {
        "id": 23,
        "category": "Deployment",
        "question": "How do I deploy VoiceAgent to production?",
        "answer": "Deployment options include: 1) Cloud-hosted (we manage everything), 2) Hybrid (your infrastructure + our APIs), 3) On-premises (Enterprise only). Most customers use cloud-hosted for fastest time-to-value. We provide deployment guides for all options."
    },
    {
        "id": 24,
        "category": "Deployment",
        "question": "What is the uptime guarantee?",
        "answer": "We guarantee 99.9% uptime for Professional plans and 99.99% for Enterprise plans. Our infrastructure runs on Google Cloud with multi-region redundancy. We publish real-time status at status.techcorp.ai."
    },
    {
        "id": 25,
        "category": "Analytics",
        "question": "What analytics are available?",
        "answer": "Our Analytics Dashboard provides: conversation transcripts, sentiment analysis, topic clustering, user intent classification, response time metrics, success/failure rates, and custom event tracking. Data can be exported via API or CSV."
    },
    {
        "id": 26,
        "category": "Analytics",
        "question": "Can I export conversation data?",
        "answer": "Yes. All conversation transcripts, audio recordings (if enabled), and metadata can be exported via API or bulk download. Formats include JSON, CSV, and audio files (WAV/MP3). Enterprise customers get dedicated data export pipelines."
    },
    {
        "id": 27,
        "category": "Compliance",
        "question": "Are you HIPAA compliant?",
        "answer": "Yes. We offer HIPAA-compliant configurations for healthcare customers, including Business Associate Agreements (BAA), encrypted storage, audit logs, and access controls. Contact our sales team for HIPAA-specific deployment."
    },
    {
        "id": 28,
        "category": "Compliance",
        "question": "Are you GDPR compliant?",
        "answer": "Yes. We are fully GDPR compliant with data processing agreements, right to erasure, data portability, and EU data residency options. Users can request data deletion at any time, and we provide detailed privacy controls."
    },
    {
        "id": 29,
        "category": "Limits",
        "question": "Are there any usage limits?",
        "answer": "Limits depend on your plan: Starter (1,000 minutes/month, 10 concurrent calls), Professional (10,000 minutes/month, 50 concurrent calls), Enterprise (unlimited with custom concurrency). Rate limits apply to API calls to ensure fair usage."
    },
    {
        "id": 30,
        "category": "Limits",
        "question": "What happens if I exceed my plan limits?",
        "answer": "If you exceed your monthly minutes, you can purchase overage at $0.15/minute or upgrade to a higher plan. Concurrent call limits trigger queueing (calls wait for availability). We send alerts at 80% and 100% usage to help you manage capacity."
    }
]
