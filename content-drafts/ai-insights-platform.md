---
slug: ai-insights-platform
title: Pivoting a CISO dashboard into an AI-first platform
meta_title: Pivoting a CISO dashboard into an AI-first platform | Kushaj Agarwal
description: How I led Axiamatic's pivot from a CISO dashboard to an AI-first platform that tells enterprise leaders what needs them, and managed 3 of 5 paying accounts, including the largest at $250K a year.
eyebrow: Axiamatic · Product Manager · Jul 2023 – Oct 2025
lede: I led Axiamatic's pivot to Automated Insights Monitoring (AIM). It reads a program's tools, chats and meetings, and shows a leader only what needs their intervention.
pn: yes
---
::: tldr
- **Problem** Leaders of big programs, such as ERP transformations, find out about blockers late, from status meetings. The signals already sit in their tools, chats and meetings, but nobody reads them all.
- **My role** First and only PM. I led the pivot from a CISO dashboard to AIM and owned implementation end to end.
- **What shipped** AIM. It pulls data from ServiceNow, Jira, Slack, Teams and meeting transcripts into a knowledge graph. A dashboard reads the graph and shows what needs a leader's intervention, with recommended next steps. Ask AX sits on top. Also AI-driven onboarding.
- **Result** AI insights with recommended actions became the core of the product. I managed 3 of 5 paying enterprise accounts, including the largest at $250K a year.
:::

## See it {#see}

There is no demo, repo or deck to link. Axiamatic's platform is proprietary. I won't show screenshots I can't share, and I won't fake any.

The diagram in [How it works](#how) is a schematic, labelled as one. It shows the path data takes from a leader's tools to a leader's next action.

## Context {#context}

Axiamatic sells an AI platform to enterprise leaders. These are the CXOs accountable for large programs, such as ERP transformations. Its job is to help them keep those programs on track.

AIM pulls data from ServiceNow, Jira, Slack, Teams and meeting transcripts, and builds a knowledge graph of the program from it. A dashboard reads that graph. It shows what needs a leader's intervention and what to do next. [Ask AX](/work/ask-ax/) sits on top of the dashboard, as the next layer, where the leader digs into what they see.

AIM replaced the CISO dashboard at the center of the product.

The company had five paying enterprise accounts. The largest paid $250K a year. I worked directly with the C-suite at the three I managed.

## The problem {#problem}

Leaders of big programs find out about blockers late, from status meetings.

The signals already exist. They are in Jira tickets, ServiceNow records, Slack and Teams threads, and meeting transcripts. But nobody reads all of it.

{{todo:add the evidence: one customer example or quote of a leader learning about a blocker late, and why the CISO dashboard didn't solve it.}}

## My role {#role}

**What I owned**

- I was the first and only product manager.
- I led the pivot from the CISO dashboard to AIM.
- I owned implementation end to end. I worked with engineering to ship it, and with customers' C-suites to run it.
- I managed three of the five paying enterprise accounts, including the largest, and worked with their C-suite directly.
- I built Customer Success from scratch, a two-person team.

**What the team owned**

- Engineering built the platform. I set what to build and the order. They built it.

## Why this problem {#why}

A leader running a big program needs one thing from its data: what needs me, and what do I do about it? A dashboard of everything doesn't answer that. A system that reads everything and shows only what needs a leader does.

That is why I moved the product from a CISO dashboard to AIM.

{{todo:what else did you weigh before the pivot (other bets, other buyers)? Add 2 to 3 sentences, with a number or an example if you have one.}}

## Key decisions {#decisions}

### 1. Make AI insights the core of the product

**The decision.** Move from a CISO dashboard to AIM, where AI-driven risk detection and recommended next actions are the product.

**What it changed.** The dashboard stopped being the core. Leaders can take the suggested next step from inside the platform, so the product ends in an action, not a read.

### 2. Scrub personal information before any AI step

**The decision.** PII is removed from the data before anything else happens to it.

**What it changed.** The AI never sees personal data.

{{todo:were names blanked out, or replaced with consistent placeholders so the same person stays recognisable across records? Say which.}}

### 3. One isolated container per customer

**The decision.** Each customer account's data goes into its own container.

**What it changed.** One customer's data never mixes with another's.

### 4. Let the AI infer missing fields

**The decision.** Not every source carries every field. A Jira ticket has a filed date and an owner. A meeting transcript has neither. For sources that don't carry a field, the AI infers it from the text.

**What it changed.** Transcripts and chats feed the same graph as Jira tickets.

{{todo:are AI-inferred values marked as inferred and tied to the passage they came from? What happens when the AI isn't sure?}}

### 5. Keep extraction and graph building as separate steps

**The decision.** The AI extraction step fills the gaps. Building the graph is a separate step after it.

{{todo:why keep these two steps separate?}}

### 6. One knowledge graph underneath the dashboard and Ask AX

**The decision.** The dashboard reads from the graph. Ask AX queries the graph directly.

**What it changed.** Both show the same facts.

### 7. Show where every fact comes from

**The decision.** What the dashboard shows, and what Ask AX answers, should point back to the actual source, so a leader can check it.

**What it changed.** A leader can verify a claim instead of taking the AI's word for it. This is also what fixed the trust problem in [Ask AX](/work/ask-ax/#trust).

{{todo:how does the dashboard show the source of an insight?}}

### 8. Let prospects see it work before they buy {#onboarding}

**The decision.** Build onboarding as AI-driven workflows. They set up a customer's initiatives and projects, connect their sources and pull the data. If a prospect isn't ready to share data, the workflow generates sample data instead.

**What it changed.** Prospects see how the system performs before they decide to buy.

{{todo:onboarding details: how long it takes, and what a prospect sees at the end.}}

## How it works {#how}

Here is the path data takes, from a leader's tools to a leader's next action.

{{figure:cd-platform|Notice: the knowledge graph is the one box everything above it feeds and everything below it reads from. A schematic of the data path, not a product screenshot.}}

1. **Source integrations.** Separate integrations for ServiceNow, Jira, Slack and Teams each pull data in. {{todo:how do meeting transcripts arrive?}}
2. **PII scrubbing.** Personal information is removed before anything else happens to the data, so the AI never sees it.
3. **Tenant-separated container.** Each customer account's data goes into its own isolated container. One customer's data never mixes with another's.
4. **Normalization.** Every record, whatever tool it came from, is put into one common shape: identity, what, when, owner and the other common fields. Not every source can fill every field. {{todo:list the full field set.}}
5. **AI extraction.** This step fills the gaps. A Jira ticket already carries its filed date and owner. A meeting transcript carries neither, so the AI infers them from the text. {{todo:what else does the AI extract beyond these fields, for example issues, blockers or dependencies?}}
6. **Knowledge graph.** A separate step. The normalized records, both source-provided and AI-inferred, become a graph of entities and the relationships between them. {{todo:entity types and the graph database used.}}
7. **Dashboard.** It pulls its data from the knowledge graph. It shows what needs intervention, with recommended next steps. {{todo:how are the next steps produced?}}
8. **Ask AX** is the next layer on top of the dashboard. The leader asks about what the dashboard shows, in chat or voice. Its queries run directly on the knowledge graph, not on the dashboard's computed data. [The Ask AX case study](/work/ask-ax/) has the detail.

Further reading: [how LLMs build knowledge graphs from unstructured text](https://neo4j.com/blog/developer/construct-knowledge-graphs-unstructured-text/) and [anonymizing PII before LLM pipelines](https://www.red-gate.com/simple-talk/data-security-privacy-compliance/how-to-anonymize-pii-in-llm-pipelines-5-key-techniques-explained/).

## What shipped {#shipped}

- **AIM**, with source integrations for ServiceNow, Jira, Slack and Teams, PII scrubbing, per-customer containers, normalization, AI extraction and a knowledge graph.
- **A dashboard** that shows what needs a leader's intervention, with recommended next steps. Leaders can take them in the platform.
- **[Ask AX](/work/ask-ax/)**, the chat and voice agent on top of the dashboard.
- **AI-driven onboarding**, with real or sample data.
- **A Customer Success function**, built from scratch with two people.

## Results {#result}

- AI insights with recommended actions became the core of the product, in place of the CISO dashboard.
- I managed **3 of 5 paying enterprise accounts**, including the largest at **$250K a year**.
- Prospects can see the system work on sample data before they decide to buy.
