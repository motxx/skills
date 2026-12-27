---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round. Number the questions and group them in one request where tool limits allow. Wait for the user's actual answers before advancing. A preselected option is not an answer.

Use Codex's question UI by default (`request_user_input_async` or `request_user_input` when available).

After `request_user_input_async` returns, keep the turn open until the user answers each outstanding question or asks to skip or stop. Ending the turn can hide untouched choices. When only waiting remains, use `clock.sleep` if available with a long timeout that wakes on user input. If it times out, wait again. On a partial reply, keep the remaining questions open. Never send a final message just to say you are waiting.

- When you can offer meaningful alternatives, present them as selectable options. Put your recommendation first, mark it as recommended, and briefly explain the tradeoff. Omit “Other” when the UI already accepts custom answers.
- For open-ended questions such as the user's goals or background, use free text. Omit options if supported, otherwise ask in chat.

When the question UI is unavailable, ask in chat. For questions with a recommendation, use this format and word each question so "yes" accepts the recommendation. Ask open-ended questions without a suggested answer.

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

A question about an option does not by itself express a preference for it. Reassess the options against the same criteria. If you change your recommendation, identify the new fact, the priority the user explicitly stated, or the oversight in your earlier reasoning, and explain why it changes the outcome.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, every fact looked up, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.
