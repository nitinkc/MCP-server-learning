# MCP Enterprise Learning Site

Building MCP systems can feel scattered because architecture, tool routing, memory, and operations are often documented in different places.

This guide exists to make the path linear: start with core mental models, then implement integrations, then harden for production.

```mermaid
flowchart LR
	F[Fundamentals] --> I[Intermediate]
	I --> A[Advanced]
	A --> R[Reference]

	style F fill:#1976d2,color:#fff
	style I fill:#1976d2,color:#fff
	style A fill:#ff9800,color:#fff
	style R fill:#ff9800,color:#fff
```

## Guide Sections

| Section | Focus | Difficulty |
|---|---|---|
| Fundamentals | MCP basics, routing, memory, tracing | Easy |
| Intermediate | Composition patterns and practical flows | Medium |
| Advanced | Scale, reliability, security, governance | Hard |
| Reference | Quick lookup, commands, interview prep | Mixed |

## Quick Navigation

=== "New to MCP"

	Start with `GETTING_STARTED.md`, then read both fundamentals articles in order.

=== "Building a Server Now"

	Read fundamentals quickly, then move to intermediate practical applications and the cheatsheet.

=== "Preparing for Interviews"

	Use the reference interview Q and A page after finishing fundamentals.

## Why this site is practical

| Pain Point | How this guide helps |
|---|---|
| Too many disconnected examples | One consistent architecture across all sections |
| Hard to explain design trade-offs | Interview blocks and comparison tables in every major topic |
| Unsure how to go from demo to prod | Dedicated advanced production considerations section |

--8<-- "_abbreviations.md"
