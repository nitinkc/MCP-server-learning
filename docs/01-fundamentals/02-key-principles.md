 # Key Principles

Enterprise MCP design is mostly about constraints, not clever prompts.

If you apply a small set of principles consistently, your server stays understandable as complexity grows.

## Principle map

```mermaid
flowchart TB
    subgraph Safety
      P1[Validate Inputs]
      P2[Least Privilege]
    end

    subgraph Reliability
      P3[Deterministic Defaults]
      P4[Graceful Fallback]
    end

    subgraph Visibility
      P5[Structured Tracing]
      P6[Feedback Loops]
    end

    P1 --> P3
    P2 --> P4
    P3 --> P5
    P4 --> P5
    P5 --> P6

    style P1 fill:#1976d2,color:#fff
    style P2 fill:#1976d2,color:#fff
    style P3 fill:#1976d2,color:#fff
    style P4 fill:#ff9800,color:#fff
    style P5 fill:#ff9800,color:#fff
    style P6 fill:#ff9800,color:#fff
```

## Practical principles

| Principle | Why it matters | Example in this project |
|---|---|---|
| Explicit contracts | Prevents ambiguous tool inputs | `route` returns a tool and named args |
| Single orchestration path | Reduces hidden logic and drift | `handle_prompt` controls execution path |
| Observability first | Makes production debugging possible | `trace` logs event + payload |
| Incremental memory | Preserves context with manageable risk | `MemoryStore.save` captures prompt/response |
| Safe fallback behavior | Keeps UX stable during uncertainty | Returns clear message when no route matches |

## Reliability score model

You can track operational reliability as a weighted score to guide rollout decisions.

$$
R = 1 - (w_f F + w_l L + w_d D)
$$

| Symbol | Meaning |
|---|---|
| `R` | Reliability score between 0 and 1 |
| `F` | Tool failure rate |
| `L` | Normalized latency penalty |
| `D` | Decision error rate for tool routing |
| `w_f, w_l, w_d` | Weights that sum to 1 based on business priority |

If `R` drops below your release threshold, freeze new features and focus on stabilization work.

## Principle trade-offs

| Trade-off | Option A | Option B | Recommended default |
|---|---|---|---|
| Routing | Fully deterministic | LLM-directed tool choice | Start deterministic, then hybrid |
| Memory | Full history | Windowed memory | Windowed for bounded latency |
| Tracing | Verbose payloads | Redacted structured events | Structured + redacted |

??? question "Why start deterministic before using full LLM routing?"
    Deterministic routing gives a stable baseline and easier debugging.
    Once behavior is measured, you can safely add model-driven flexibility.

??? question "How should we set reliability thresholds?"
    Tie thresholds to business impact, not engineering preference.
    For user-facing tools, set stricter thresholds for failure and latency before rollout.

??? question "What principle is most often ignored in early projects?"
    Structured observability.
    Teams often postpone it and then lose weeks diagnosing behavior they cannot see clearly.

--8<-- "_abbreviations.md"

