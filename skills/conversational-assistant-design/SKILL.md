---
name: conversational-assistant-design
description: "Use when designing or improving a conversational assistant (chat or messaging channels) with dialogue flows, context handling, escalation to a human, and channel constraints. Use para projetar ou melhorar um assistente conversacional (chat ou canais de mensagem): fluxos de diálogo, contexto, repasse a um atendente humano e limites de cada canal."
---

# Conversational assistant design

This skill covers **the conversation experience and flow**. See [rag-and-grounded-answers](../rag-and-grounded-answers/SKILL.md) for retrieval and cited answers, [llm-structured-outputs-and-tool-contracts](../llm-structured-outputs-and-tool-contracts/SKILL.md) for tool contracts, [llm-output-safety-guardrails](../llm-output-safety-guardrails/SKILL.md) for safeguards, and [ai-course-tutor-design](../ai-course-tutor-design/SKILL.md) for course tutoring.

## Part 1 — Reading and planning

1. Define the assistant's objective, the tasks it resolves end to end, and its scope limits. Review questions human agents have received and prioritize frequent and high-cost cases.
2. Choose channels and modalities, including text, voice, and images. For voice, keep sentences short, confirm important values aloud, handle recognition errors, and offer another route. For multimodal input, explain what was understood from the image or audio before acting. For team tools, restrict commands by permission and record who requested actions. Document channel limits for messages, controls, media, response windows, identity, consent, and automated-assistant disclosure.
3. Design main flows with explicit conversation states. Specify questions, confirmations before acting, and recovery when an input is unclear. Give each flow a clear outcome such as resolution, handoff, or closure.
4. Define human handoff triggers such as a user request, repeated failure, sensitive topics, or risky actions. Decide what context to transfer, how to handle out-of-hours requests, and what wait to communicate.
5. Specify what persists within and across conversations, retention periods, how users can review and delete memory, and how data is isolated between people and organizations.

## Part 2 — Implementation and validation

1. Implement flows with confirmation before irreversible effects and ask only necessary questions. Respond briefly in the defined tone and offer options when there are few alternatives.
2. Handle out-of-scope messages, ambiguity, other languages, unnecessary personal data, attempts to bypass rules, and silence. Use authoritative sources for policies, prices, and deadlines and acknowledge uncertainty when information is unavailable.
3. Build a conversation test set using real cases with expected responses or outcomes. Run it whenever prompts, tools, or models change, using [agent-evaluation-and-regression](../agent-evaluation-and-regression/SKILL.md).
4. Monitor automated resolution, handoff, abandonment, satisfaction, and unanswered questions. Review sampled conversations with privacy protections.

## Deliverables

Deliver the scope and channels, conversation flows and handoff triggers, memory policy, test conversations and results, monitored metrics, and known limitations.

For a full review or audit, deliver both `.md` and `.pdf` reports even in read-only mode. Follow project-review-router when available. In standalone installations render the Markdown locally with summary, severity, evidence, actions and limits. Verify both files and report any generation failure.

### Example

For a WhatsApp order assistant, handle status requests and duplicate copies of order documents. Confirm before canceling and transfer to a human after two failures or for a billing dispute, with a concise history. Test 30 real conversations before expanding access.

## Related skills

- [rag-and-grounded-answers](../rag-and-grounded-answers/SKILL.md) for cited answers based on documents.
- [llm-structured-outputs-and-tool-contracts](../llm-structured-outputs-and-tool-contracts/SKILL.md) for assistant actions.
- [llm-output-safety-guardrails](../llm-output-safety-guardrails/SKILL.md) for personal data, refusals, and prohibited content.
- [chat-bot-and-messaging-app-development](../chat-bot-and-messaging-app-development/SKILL.md) for publishing on Slack, Teams, Discord, Telegram, or WhatsApp.
- [realtime-voice-agents](../realtime-voice-agents/SKILL.md) for assistants that talk by voice, with turn-taking and latency limits.

In a partial installation, apply the equivalent minimum checks and record any pending work.
