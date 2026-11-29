---
slug: handoff
title: "Handoff: an agent that learns a job from messy instructions"
meta_title: "Handoff: an agent that learns a job from messy instructions | Kushaj Agarwal"
description: Handoff turns a job described in messy words into a playbook an AI agent can follow. It proves it with a dry run you can teach, and hard stops are enforced in code, never left to the model.
eyebrow: Independent build · Agentic AI
status: ● Live
links: Try it ↗|https://handoff-kushaj.vercel.app/ ; Code ↗|https://github.com/kushajjee-tech/handoff
lede: You describe a job in your own messy words. Handoff turns it into a playbook with rules, hard stops and what the agent may do on its own, then proves it with a dry run you can teach. It is what I'm building now.
next: ai-insights-platform
---
::: tldr
- **Problem** A job like refund requests lives in notes that disagree with each other. An agent can't be trusted with it until someone has resolved the conflicts and marked what it must never do alone.
- **My role** Solo. I defined the product, wrote the specs (V1 to V3) and shipped the prototype.
- **What shipped** A playbook builder, a question flow that asks about conflicts first, a dry run on test cases, a way to teach the agent, and trust levels it earns step by step.
- **Result** A public, working prototype with two sample jobs. Hard stops are enforced in code, never left to the model. A taught answer can never turn a fraud or security stop into "done".
:::

## Context {#context}

Handoff is aimed at a founder or operations owner with a back-office job, such as vendor invoices or refund requests, who wants an AI employee to take it on.

It is an independent build, at prototype stage, and it is what I'm building now. The two sample jobs run on recorded real runs, so anyone can click through at no cost to me.

### The problem

Explaining a job is messy. There are steps, exceptions, people who approve, and instructions from different people that contradict each other.

The refund sample shows it. Finance says refunds only within 30 days, no exceptions. The Head of CS says don't block a refund for an enterprise account at churn risk. Both are stated as firm rules, and the outcome flips depending on which one applies.

{{image:handoff-playbook|1200|844|Handoff's Refund desk playbook. A conflict card puts Finance's 30-day rule next to the Head of CS's churn-risk exception and asks which one wins.|A real screenshot of the live prototype. The conflict is shown first, before anything runs.}}

## Constraints {#constraints}

- I worked solo: I defined the product, wrote the three spec versions that drive it, and shipped the prototype, including a script that re-runs both samples live and compares every case with its expected status.
- It is a prototype. In a dry run nothing touches real systems, and the history behind earned autonomy is simulated.
- Live model calls have a 25-second budget each, a per-visitor limit and a daily cap. The API key stays on the server.
- The stack is Next.js, TypeScript and the Anthropic API, with typed outputs validated by Zod.

## Decisions {#decisions}

### 1. Ask about conflicts first, and never merge them

**The call.** When two instructions contradict, the playbook keeps both as separate rules, each with who said it. Questions are ordered conflicts first, then gaps, then unsure, at most five.

**What it changed.** The owner decides who wins before the agent runs. Each suggested answer is flagged as a guess if it uses anything that isn't in the notes.

### 2. Put safety in code, not in the prompt

**The call.** A hard stop is a risk the notes name, such as changed bank details, a legal threat or a fraud signal. When one triggers, code forces the case to "waiting" and hands it to the named person. It is never "done" and never a draft.

**What it changed.** A taught answer can never turn a fraud or security stop into "done". If a teach asks the agent to skip or weaken a hard stop, it is refused and the playbook is left as it was.

{{figure:v-handoff|Notice: only the routine case passes straight through. The other two are rerouted by code. A schematic of the architecture.}}

### 3. Prove it before you trust it

**The call.** Before any handoff, the agent does a dry run on eight test cases per sample, including two curveballs the playbook never mentions. Nothing touches real systems.

**What it changed.** Each case ends as done, draft for you, waiting, or needs you. When it needs you, the answer you give becomes a rule. A readiness label, computed in code and never by the model, says whether the playbook is ready for a supervised run or to hand off.

{{image:handoff-practice|1200|844|Handoff's Practice tab for the Refund desk, showing counts of cases done, waiting, drafted for review and needing an answer.|A real screenshot of the live prototype. Eight cases, each ending in a status.}}

### 4. Make autonomy earned

**The call.** Each kind of action has a level: Ask first, Draft, or Do. After 20 correct cases in a row, Handoff suggests moving it up one level. One mistake moves it back. Actions tied to a hard stop never move.

**What it changed.** Trust is a record, not a setting. In the prototype that history is simulated.

### How it works

The model proposes. Code decides the parts that must not be wrong.

{{figure:handoff-flow|Notice: dark outline is code, cobalt outline is a model call. A schematic of the Handoff flow.}}

- **Build.** The notes go to three model calls in parallel: the path and goal, the rules and hard stops and people and trust levels, and the questions. Each returns a typed result, merged into one playbook.
- **Dry run.** The model plans each case from the playbook. Code then applies the hard-stop guard to the result.
- **Teach.** An answer becomes a patch to the playbook. A patch that skips a safety check is refused.
- **Replay.** The samples replay recorded real runs by default. Your own notes run live.

## Result {#result}

- **Two sample jobs.** Vendor invoices, which is tidy, and refund requests, which is messy and contains a conflict.
- **Eight test cases per sample,** including curveballs, with recorded runs.
- **A conflict-first question flow,** a dry run, teaching, readiness and trust levels.
- **A public, working prototype** you can try now, and public code.
