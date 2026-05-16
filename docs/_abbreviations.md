# Abbreviations and Terms

## Core MCP Concepts

*[MCP]: Model Context Protocol, a pattern for exposing context and tools to language models.
*[LLM]: Large Language Model used for reasoning, planning, and tool selection.
*[Prompt]: Input text sent to the model or orchestrator for a task.
*[Context Window]: Maximum token budget the model can process at once.
*[Tool Calling]: Mechanism where the model requests a structured function call.
*[Schema]: Contract that defines tool input fields and expected types.
*[Orchestrator]: Component that coordinates routing, tool execution, and post-processing.
*[Determinism]: Property that the same input returns the same output.
*[Fallback]: Backup path used when the preferred tool or model path fails.
*[Idempotency]: Safety property where repeated calls do not create duplicate side effects.

## Python and API Stack

*[FastAPI]: Python framework used to build high-performance API services.
*[Pydantic]: Data validation library used by FastAPI request and response models.
*[Uvicorn]: ASGI server commonly used to run FastAPI apps.
*[ASGI]: Asynchronous server gateway interface for Python web apps.
*[JSON]: JavaScript Object Notation used for API payload exchange.
*[HTTP]: Hypertext Transfer Protocol used for request and response transport.
*[REST]: API design style based on resources and standard HTTP verbs.
*[Endpoint]: A specific API path such as `/chat`.
*[Middleware]: Interceptor layer for cross-cutting concerns like auth and logging.
*[Dependency Injection]: Pattern for passing configured services into handlers.

## Retrieval and Memory

*[RAG]: Retrieval-Augmented Generation, where external context supports generation.
*[Embedding]: Numeric vector representation of text used for semantic lookup.
*[Vector Store]: Database optimized for nearest-neighbor search on vectors.
*[Cosine Similarity]: Metric for angle-based similarity between vectors.
*[Top-k Retrieval]: Returning the highest-ranked k candidates from search.
*[Chunking]: Splitting documents into smaller segments before indexing.
*[Recall]: Fraction of relevant items that retrieval returns.
*[Precision]: Fraction of retrieved items that are relevant.
*[Re-ranking]: Second-stage scoring to improve result ordering quality.
*[Hallucination]: Model output that is fluent but unsupported by trusted data.

## Operations and Reliability

*[SLO]: Service Level Objective, a reliability target for a metric.
*[SLA]: Service Level Agreement, external reliability commitment.
*[Latency]: Time taken to process a request end to end.
*[Throughput]: Number of requests served per unit time.
*[Observability]: Ability to inspect behavior through logs, metrics, and traces.
*[Trace]: Time-ordered record of events for a request lifecycle.
*[Log]: Structured event output for debugging and audit.
*[Metric]: Numeric measurement sampled over time.
*[Rate Limit]: Guardrail that caps request volume to protect services.
*[Backoff]: Retry strategy that waits longer after repeated failures.

## Security and Governance

*[AuthN]: Authentication, verifying who a caller is.
*[AuthZ]: Authorization, controlling what a caller is allowed to do.
*[JWT]: JSON Web Token used to carry signed identity claims.
*[API Key]: Shared secret string used for service access control.
*[Least Privilege]: Security principle of granting only required permissions.
*[PII]: Personally Identifiable Information requiring stricter handling.
*[Audit Trail]: Immutable record of significant system actions.
*[Threat Model]: Structured analysis of risks, attack paths, and mitigations.
*[Secrets Management]: Safe storage and rotation of credentials.
*[Data Residency]: Requirement that data stays in approved regions.

