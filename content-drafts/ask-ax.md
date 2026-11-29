---
slug: ask-ax
title: "Ask AX: the chat and voice agent leaders trust enough to act on"
meta_title: "Ask AX: the chat and voice agent leaders trust enough to act on | Kushaj Agarwal"
description: I owned Ask AX, the chat and voice agent on top of Axiamatic's dashboard, from scratch. Leaders weren't acting on its answers until we showed where each one came from.
eyebrow: Axiamatic · Product Manager · Agentic AI
lede: A chat and voice agent on top of the dashboard. Leaders didn't act on its answers until each one showed its source.
pn: yes
---
::: tldr
- **Problem** Project leaders weren't acting on the suggestions Ask AX gave. The answers came without citations, so leaders couldn't trust the AI.
- **My role** First and only PM. I owned Ask AX from scratch: prototyping, the output format, the quality signals, the evaluation suite and the citations fix.
- **What shipped** A chat and voice agent on top of the dashboard. A leader asks about their programs, and the question runs as a query directly on the knowledge graph. It remembers the conversation, and each answer shows where it comes from.
- **Result** Executives reach the root cause of an issue in minutes. Once answers showed their sources, leaders began acting on them. The result is qualitative.
:::

## See it {#see}

There is no demo, repo or deck to link. Ask AX is part of Axiamatic's proprietary platform, so I have no screenshots to share, and I won't fake any.

The diagram in [How it works](#how) is a schematic, labelled as one. It shows how a question becomes an answer, and where Ask AX sits in the product.

## Context {#context}

Ask AX is where an executive asks a question about their programs, by typing or by speaking, and gets the answer back as chat or voice, whichever they prefer. Two example questions: "How many critical risks do we have?" and "Why is this initiative off track?"

It sits on top of the dashboard in [Axiamatic's AI platform](/work/ai-insights-platform/). The dashboard shows what needs attention. Ask AX is where the leader digs into it. Its queries run directly on the knowledge graph, not on the dashboard's computed data.

It remembers the conversation, so follow-up questions work. I also built an evaluation suite to test it.

Executives at Axiamatic's paying enterprise accounts use it. It is not a general chatbot. It exists to diagnose an issue and get to its root cause in minutes.

## The problem {#trust}

**Symptom.** Project leaders were not acting on the suggestions Ask AX gave.

**What I assumed.** I thought the recommendations were too granular. That was my hypothesis, not a finding.

**Cause.** I talked to users, and the cause was different. The answers came without citations. Leaders couldn't see where an answer came from, so they couldn't check it, and they didn't trust the AI.

Some of the facts in the graph are inferred by AI, for example from meeting transcripts, rather than read from a source field. That is part of why leaders needed to see sources.

**Fix.** Show where each answer comes from, so a leader can check it. Each fact in the graph keeps a link to the record it came from. An answer shows those links next to the claim, so a leader can open the Jira ticket, the Slack message or the transcript passage.

**Result.** Leaders began acting on the answers. I have no numbers for this and I won't invent any.

## My role {#role}

**What I owned**

- Ask AX, from scratch, as the first and only PM.
- The prototypes: visual, text and voice.
- The choice of output format.
- The quality signals.
- The evaluation suite.
- The citations fix.

**What the team owned**

- Customers tested the prototypes before engineering committed. Engineering built what we chose.

## Why this problem {#why}

The dashboard shows what is wrong. Leaders then ask "why?" and "what do I do?", and were going back to people and spreadsheets to find out. Ask AX answers the follow-up in the same place.

An answer a leader won't act on is worth nothing. So once the follow-ups had a home, trust was the problem to fix.

## Key decisions {#decisions}

### 1. A semantic layer before the LLM

**The decision.** Map the words a customer uses to exact definitions in the data before the LLM writes anything.

**What it changed.** The same term always means the same thing.

For example, "critical risk" and "off track" each have one definition. Whoever asks, and however they phrase it, the same definition runs.

### 2. The LLM writes a query. It doesn't answer from its own knowledge

**The decision.** The LLM generates a query on the knowledge graph instead of answering from what it already knows.

**What it changed.** Numbers and facts come from the data.

### 3. Ask AX queries the knowledge graph directly

**The decision.** It doesn't read the dashboard's computed data.

**What it changed.** Answers don't depend on what the dashboard happens to show.

### 4. Voice and chat as two ways in and out of one flow

**The decision.** I tested visual, text and voice prototypes with customers before choosing the output format. Ask AX shipped with chat and voice.

**What it changed.** Engineering committed to a format only after customers had used the options.

**Why both.** Executives work in different settings. Some type, and some would rather talk. One flow serves both, so the answer is the same either way.

### 5. Carry context forward

**The decision.** Earlier questions and answers are kept.

**What it changed.** Follow-up questions work without repeating context.

### 6. Build an evaluation suite

**The decision.** I built a test suite to check Ask AX's answers.

**How.** A fixed set of questions with known-good answers. I run Ask AX against it after a change, and check that the query returns the right facts and that the answer matches them and cites the right records.

**What it changed.** A change to the prompts or the model can be tested before leaders see it.

### 7. Show where answers come from

**The decision.** Each answer points back to its source.

**What it changed.** Leaders can verify an answer, and they began acting on it.

### 8. Measure whether people act, not only whether they like it

**The decision.** Two quality signals: thumbs up or down on answers, and whether the user took a next action from the chat.

**What it changed.** I could see both how an answer was received and whether it led anywhere.

## How it works {#how}

An LLM writes the query and phrases the answer. The data comes from running the query on the graph, not from the LLM's memory. That is why answers are grounded in the customer's real data.

{{figure:cd-askax|Notice: the question reaches the knowledge graph as a query, and what comes back is the data, not the model's memory. A schematic of the Ask AX flow, not a product screenshot.}}

1. **Question in.** The customer types it, or speaks it and it is converted to text.
2. **Semantic layer.** It maps the words the customer uses to exact definitions in the data, so the same term always means the same thing.
3. **LLM and query generator.** Using the semantic layer's definitions, the LLM turns the question into a query on the knowledge graph.
4. **Run the query.** The query runs directly on the knowledge graph, and the results come back.
5. **Response.** The results are turned into a chat reply or spoken voice, as the customer wants.
6. **Context carry-forward.** Earlier questions and answers are kept, so a follow-up like "what about the other team?" is understood.
7. **Evaluation suite.** A test suite I built to check Ask AX's answers.

Ask AX is the top layer. It sits on the dashboard, not beside it, and the thin line in the stack at the bottom of the diagram is where its queries run.

Further reading: [why LLM-written graph queries need guarding, and how to test them](https://arxiv.org/html/2412.18702v2).

## What shipped {#shipped}

- **A chat and voice agent** on top of the dashboard.
- **A semantic layer** and a query generator that run queries directly on the knowledge graph.
- **Conversation memory,** so follow-ups work.
- **Answers that show their sources.**
- **An evaluation suite** and two quality signals: thumbs up or down, and whether users took a next action.

## Results {#result}

Results are qualitative.

- Executives get to the root cause of an issue in minutes.
- After answers showed their sources, leaders began acting on suggestions they had been ignoring.

I have no numbers for this and I won't invent any.

## What I'd do differently {#change}

- **Outcome measurement.** I measured whether users acted. I didn't measure whether acting led to a better outcome for the program. I'd close that loop.
- **Human-in-the-loop design.** I'd design explicitly where a person reviews or overrides what the AI recommends.
