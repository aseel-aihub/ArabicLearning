# Voice activation — deliberately blocked
Existing owner agent is retained. No ElevenLabs credentials or live calls were used.
The server's token endpoint always returns 503 even if an environment flag is changed. The invitation check and atomic SQLite reservation primitive are tested independently; the reservation is NOT connected to an actual provider call. This protects credits but does not constitute end-to-end one-session enforcement.

Future implementation must use official @elevenlabs/react SDK, ConversationProvider, useConversation, a server-only WebRTC token endpoint and validated clientTools. The owner must configure authenticated agent, allowed origins, max duration (initial suggestion 120 s), and verify token replay behavior. Never use a public agentId as the browser's authorization mechanism. Use a global budget, per-day cap, revocation, and durable database before opening public traffic. Require a one-use high-entropy code, atomic claim before provider call, fail closed on uncertain issuance, and do not automatically issue another token. Validate with provider mocks then one owner-approved live test.

Docs: https://elevenlabs.io/docs/eleven-agents/libraries/react
The SDK is not installed or integrated in this build; it is intentionally deferred to the next activation phase. The original Apple agent specifications remain intact under ArabicLearning/Agent.
