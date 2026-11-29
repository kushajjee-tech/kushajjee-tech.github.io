---
slug: rest-api-connector
title: One connector for any REST API
meta_title: One connector for any REST API: Hevo and Nexla | Kushaj Agarwal
description: How I built a generic REST API connector at Hevo (35+ sources in under 3 months, 200+ live pipelines), raised the source connection rate from 25% to 65%+, and took the idea further at Nexla.
eyebrow: Hevo Data → Nexla · Data integration
lede: At Hevo I built a connector that pulls from any REST API without engineering work per source. I then owned the connection rate, and at Nexla took the idea further with a config-driven layer.
next: handoff
---
::: tldr
- **Problem** Long-tail sources had no native connector and needed engineering work. And the source connection rate was 25%.
- **My role** At Hevo, I owned source integrations for a 16-person team, 8 of them engineers, and the source connection rate, a metric the CTO reviewed. At Nexla, I was a product management consultant.
- **What shipped** A generic REST API connector. A pre-flight config test, pipeline recovery and Data Spike Alerts. At Nexla, a config-driven layer that bundles REST pipelines into ready connectors.
- **Result** At Hevo, 35+ new sources in under 3 months and 200+ live customer pipelines. Connection rate from 25% to 65%+ in two quarters. At Nexla, new source launches from ~3 weeks to under 2 days.
:::

## Business context

Hevo Data is a no-code ETL/ELT platform. While I owned source integrations, it grew from about 100 to more than 1,000 paying customers.

I owned the roadmap and ran sprint grooming, user stories and business cases for a 16-person cross-functional team, 8 of them engineers. In that time I launched 9 source integrations, powering 290+ pipelines and 236M+ events a month, and shipped 7+ capabilities adopted by 35+ of the top 70 paying customers.

## One connector for any REST API {#generic}

Long-tail sources had no native connector, and each one needed engineering work.

**The call.** Build one connector that works with any REST API, instead of a dedicated connector per source.

The user supplies four things. The engine handles the rest.

| Input | What the user supplies |
|---|---|
| URL | Where the API lives |
| Auth | How to authenticate |
| Pagination | How the API pages through results |
| Records path | Where the records sit in the response |

{{figure:rest-connector-flow|A schematic of the generic connector flow, not a product screenshot.}}

### What it changed

- **Long-tail sources no longer needed engineering work.** A customer could connect a source we had never built.
- **It showed which sources deserved native connectors.** Usage of the generic connector told us where a dedicated connector was worth building.

**Result:** 35+ new sources in under 3 months, and 200+ live customer pipelines.

## Making connections succeed {#connections}

I owned the source connection rate, a metric the CTO reviewed. The logic is simple: if a source can't connect, there is no pipeline and no usage. It is the first number that matters.

I raised it from **25% to 65%+ in two quarters.**

{{figure:connection-funnel|A schematic of where connection rate sits, not a product screenshot.}}

The work behind that number, in four capabilities:

- **Pre-flight config test.** During setup, it shows real rows before a pipeline is created. A wrong setting shows up while the user is still setting up.
- **Pipeline recovery from checkpoints.** A pipeline that fails recovers from where it stopped.
- **Data Spike Alerts.** They protect customers from surprise usage bills.
- **Lookback window for Google Analytics.** For sources that revise past data.

## Taking it further at Nexla {#nexla}

At Nexla I was a product management consultant from December 2025 to February 2026.

**The call.** Add a config layer on top of a generic REST API connector, and ship ready connectors for long-tail sources.

I shipped the generic REST API connector and a config-driven wrapper. The wrapper bundles REST pipelines, including API chaining and child calls, into ready connectors. Pendo is one example.

{{figure:nexla-before-after|A schematic of the launch path before and after, not a product screenshot.}}

**Result:** new data-source launches dropped from about 3 weeks to under 2 days.

I also defined an embedded integrations offering for SaaS platforms, with a PRD and a prototype.

## What shipped and results

**At Hevo Data**

- **Shipped:** the generic REST API connector, the pre-flight config test, pipeline recovery from checkpoints, Data Spike Alerts and the lookback window for Google Analytics.
- **Result:** 35+ new sources in under 3 months, 200+ live customer pipelines, and a connection rate up from 25% to 65%+ in two quarters.

**At Nexla**

- **Shipped:** the generic REST API connector, a config-driven wrapper for long-tail sources, and an embedded integrations offering (PRD and prototype).
- **Result:** new data-source launches from about 3 weeks to under 2 days.
