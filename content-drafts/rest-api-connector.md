---
slug: rest-api-connector
title: One connector for any REST API
meta_title: One connector for any REST API: Hevo and Nexla | Kushaj Agarwal
description: How I built a generic REST API connector at Hevo (35+ sources in under 3 months, 200+ live pipelines) and took the idea further at Nexla, cutting new source launches from about 3 weeks to under 2 days.
eyebrow: Hevo Data → Nexla · Data integration
lede: Instead of hand-coding a connector for every API, I built one generic REST connector driven by a config file. A new source became "write a config", not "write a connector".
pn: yes
---
::: tldr
- **Problem** Every new source meant building another connector: auth, pagination, schema and errors, all done again. That was slow, and customers waited.
- **My role** At Hevo, I owned source integrations for a 16-person team, 8 of them engineers. At Nexla, I was a product management consultant.
- **What shipped** At Hevo, a generic REST API connector, plus a pre-flight config test, pipeline recovery from checkpoints, Data Spike Alerts and lookback windows. At Nexla, a config-driven layer that bundles chained and child calls into ready connectors.
- **Result** At Hevo, 35+ new sources in under 3 months, 200+ live customer pipelines, and a source connection rate from 25% to 65%+. At Nexla, new source launches from about 3 weeks to under 2 days.
:::

## See it {#see}

There is no demo, repo or deck to link. The Hevo and Nexla work is proprietary, so I can't show the product, and I won't fake a screenshot.

The two diagrams in [How it works](#how) are schematics, labelled as such. One shows how a config becomes a pipeline. The other shows how Nexla's config layer shortened a launch.

## Context {#context}

Hevo Data is a no-code ETL/ELT platform. ETL and ELT are the pipelines that move data from a source, such as a SaaS app, into a warehouse. While I owned source integrations, Hevo grew from about 100 to more than 1,000 paying customers.

In that time I launched 9 source integrations, powering 290+ pipelines and 236M+ events a month. I also shipped 7+ capabilities that 35+ of the top 70 paying customers adopted.

Later I worked at Nexla as a product management consultant, from December 2025 to February 2026, and took the idea further.

## The problem {#problem}

Every new source meant building another connector. Auth, pagination, schema and errors were all done again, for each one. That was slow, and customers waited.

Long-tail sources, the ones without a native connector, each needed engineering work before a customer could use them.

At Nexla the same cost showed up in time. A new data-source launch took about three weeks.

## My role {#role}

**At Hevo Data**

- I owned the roadmap for source integrations.
- I ran sprint grooming, user stories and business cases for a 16-person cross-functional team, 8 of them engineers.

**At Nexla**

- I was a product management consultant, from December 2025 to February 2026.
- I shipped the generic REST API connector and a config-driven wrapper.
- I defined an embedded integrations offering for SaaS platforms, with a PRD and a prototype.

**What the team owned.** Engineering built the connectors. I decided what to build and in what order.

## Why this problem {#why}

Most REST APIs follow the same few patterns. So the work of a new connector was mostly repeated work. One connector plus a config could cover them.

{{todo:what else did you weigh at Hevo before choosing this? Add 1 to 2 sentences if you remember.}}

## Key decisions {#decisions}

### 1. One generic connector instead of one per source {#generic}

**The decision.** Build one connector that works with any REST API, instead of a dedicated connector for each.

**What it changed.** Each new source is cheaper, and odd APIs are handled through config. Long-tail sources no longer needed engineering work, so a customer could connect a source we had never built. Usage of the generic connector also showed which sources deserved a native connector.

**Result:** 35+ new sources in under 3 months, and 200+ live customer pipelines.

### 2. Config files instead of code per source

**The decision.** A source is described by a config file, not by new code.

**What it changed.** New sources are faster to launch and easier to hand over.

### 3. Fix setup failures before adding more sources

**The decision.** Work on getting customers connected, not only on adding sources. Setup was where customers dropped off.

**What it changed.** A connector that doesn't connect is worth nothing, so four capabilities shipped alongside the connector. They are in [How it works](#connections).

**Result:** source connection rate from 25% to 65%+. {{todo:how did you measure the 25% to 65%+?}}

## How it works {#how}

### One connector, any REST API (Hevo)

A config file is the only thing that changes per source. Everything else is the same engine.

{{figure:cd-connector|Notice: only the config file changes per source. A schematic of how a config becomes a pipeline, not a product screenshot.}}

1. **Config.** It describes the API: base URL, endpoints and parameters.
2. **Auth.** Whichever way the source authenticates. {{todo:which auth types actually shipped?}}
3. **Pagination.** How to page through the results. {{todo:which pagination types actually shipped?}}
4. **Records path.** Where in the response the actual records sit.
5. **Schema.** Inferred from the records, with changes detected.
6. **Pipeline.** Records flow to the destination, incrementally.

### Making connections succeed (Hevo) {#connections}

Setup was where customers dropped off, so a lot of the work went into getting them connected. Four capabilities:

- **Pre-flight config test.** It checks the config works before the pipeline is created. During setup it shows real rows, so a wrong setting shows up while the user is still setting up.
- **Data Spike Alerts.** They warn when data volume suddenly jumps, and protect customers from surprise usage bills.
- **Pipeline recovery from checkpoints.** A pipeline that fails resumes from where it stopped, not from zero.
- **Lookback windows,** for example for Google Analytics. They re-read recent data that a source revises late.

### The Nexla config layer {#nexla}

Some sources need more than one call. A source may need a list fetched first, then the details for each item (child calls). Or it may need one call's output chained into the next.

At Nexla I shipped the generic REST API connector and a config-driven wrapper on top of it. The wrapper bundles chained calls and child calls into a ready connector. Pendo is one example. A new source is a config, not new code.

{{figure:cd-nexla|Notice: the work moves from building a connector per source to writing a config. A schematic of the launch path before and after, not a product screenshot.}}

**Result:** new source launches from about 3 weeks to under 2 days. {{todo:is there a source where it took hours? I won't write "hours" until you confirm. Also: the Nexla sources and examples besides Pendo.}}

## What shipped {#shipped}

**At Hevo Data**

- The generic REST API connector.
- The pre-flight config test.
- Pipeline recovery from checkpoints.
- Data Spike Alerts.
- Lookback windows, for example for Google Analytics.

**At Nexla**

- The generic REST API connector.
- A config-driven wrapper that bundles chained and child calls into ready connectors.
- An embedded integrations offering for SaaS platforms (PRD and prototype).

## Results {#result}

**At Hevo Data**

- 35+ new sources in under 3 months.
- 200+ live customer pipelines.
- Source connection rate from 25% to 65%+.
- 7+ capabilities adopted by 35+ of the top 70 paying customers.
- 9 source integrations launched, powering 290+ pipelines and 236M+ events a month.

**At Nexla**

- New source launches from about 3 weeks to under 2 days.

## What I'd do differently {#change}

- **Templates from day one.** I'd ship ready-made templates for the most-requested APIs from the start.
- **Instrument every setup step from day one.** I'd measure where setup fails from the first release, not after.
