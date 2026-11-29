---
slug: ask-ax
title: Why executives ignored AI recommendations, and the fix
meta_title: Why executives ignored AI recommendations, and the fix | Kushaj Agarwal
description: I owned Ask AX, a chat and voice assistant for executives, from scratch. Leaders weren't acting on its recommendations until we showed where each one came from.
eyebrow: Axiamatic · Product Manager · Agentic AI
lede: Executives weren't acting on the AI's recommendations. I assumed I knew why. Talking to users showed I was wrong.
next: rest-api-connector
---
::: tldr
- **Problem** Executives weren't acting on AI recommendations.
- **My role** I owned Ask AX from scratch: prototyping, the output format, the quality signals and the fix.
- **What shipped** A chat and voice assistant for diagnosing issues, with a citation on each recommendation linking it to the underlying data.
- **Result** Executives reach the root cause of an issue in minutes. Once citations were added, leaders began acting on recommendations. The result is qualitative.
:::

## Context {#context}

Ask AX is the top layer of AIM, [Axiamatic's AI platform](/work/ai-insights-platform/) for executives running large programs. Executives at Axiamatic's paying enterprise accounts use it.

It is not a generic chatbot. Executives use it to dig into an issue and diagnose it, and get to the root cause in minutes.

### The problem {#trust}

The platform recommended next actions. Executives weren't acting on them.

I assumed the recommendations were too granular. That was my hypothesis, not a finding.

So I talked to users. They didn't trust the recommendations, because they couldn't see where they came from.

## Constraints {#constraints}

- I owned Ask AX from scratch: the prototypes, the choice of output format, the quality signals and the citations fix.
- Customers tested the prototypes before engineering committed. Engineering built what we chose.
- Ask AX is scoped to diagnosis, not general conversation.
- Quality was judged by two signals, thumbs up or down and whether a user took a next action. There was no formal eval set.

## Decisions {#decisions}

### 1. Test the format with customers before choosing it

**Options.** Visual, text or voice.

**The call.** I tested visual, text and voice prototypes with customers before deciding the output format.

**What it changed.** Engineering committed to a format only after customers had used the options. Ask AX shipped as a chat and voice assistant.

### 2. Build for diagnosis, not for conversation

**The call.** Ask AX exists to help an executive dig into an issue and reach its root cause. It is not a general-purpose chatbot.

**What it changed.** The job was clear: from a question to a root cause, in minutes.

{{figure:ask-ax-flow|Notice: every recommendation passes through a citation before the executive acts. A schematic of the Ask AX flow.}}

### 3. Fix the reason, not my hypothesis

**Options.** Rework the recommendations to be less granular, which is what I first assumed. Or show where each recommendation comes from.

**The call.** Citations. Each recommendation links to the underlying data.

**What it changed.** Leaders began acting on the recommendations.

{{figure:v-ask-ax|Notice: the fix wasn't changing the recommendations. It was showing their source. A schematic, not a product screenshot.}}

### 4. Measure whether people act, not only whether they like it

**The call.** Two quality signals: thumbs up or down on answers, and whether the user took a next action from the chat.

**What it changed.** I could see both how an answer was received and whether it led anywhere.

## Result {#result}

- **A chat and voice assistant** for diagnosing issues.
- **Citations** on each recommendation, linking to the underlying data.
- **Two quality signals**: thumbs up or down, and whether users took a next action.

Results are qualitative. Executives get to the root cause of an issue in minutes. After citations, leaders began acting on recommendations they had been ignoring.

## What I'd change {#change}

I'd close three gaps I knew about.

- **Formal evals.** I judged quality with thumbs and actions taken. I'd build a formal eval set up front, so a change to the model or the prompts can be tested before customers see it.
- **Outcome measurement.** I measured whether users acted. I didn't measure whether acting led to a better outcome for the program. I'd close that loop.
- **Human-in-the-loop design.** I'd design explicitly where a person reviews or overrides what the AI recommends.
