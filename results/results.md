<!-- fingerprint: {"code": "034d03732a", "golden": "e43eac7d59", "id": "3327b70892", "index": "8f89b137e4", "models": "groq:openai/gpt-oss-120b + control groq:openai/gpt-oss-20b | judge groq:openai/gpt-oss-20b", "n_chunks": 4641, "n_golden": 92} -->
*fingerprint `3327b70892`: golden `e43eac7d59` (92 questions), index `8f89b137e4` (4641 chunks), code `034d03732a`, models `groq:openai/gpt-oss-120b + control groq:openai/gpt-oss-20b | judge groq:openai/gpt-oss-20b`*

*46 questions in this generation evaluation (the retrieval ablation uses all 78 answerable golden questions). Generator: `groq:openai/gpt-oss-120b`; judge: `groq:openai/gpt-oss-20b`; retrieval: `st:BAAI/bge-small-en-v1.5 + BM25 + cross-encoder:cross-encoder/ms-marco-MiniLM-L-6-v2; store=chroma`; graph engine: `langgraph`.*

### Retrieval ablation (answerable questions, page-level gold)

| Retriever | Hit@1 | Hit@3 | Hit@5 | Recall@3 | Recall@5 | MRR |
|---|---|---|---|---|---|---|
| Dense only | 59.0 | 84.6 | 92.3 | 80.1 | 88.5 | 0.727 |
| BM25 only | 56.4 | 76.9 | 88.5 | 72.4 | 86.5 | 0.685 |
| Hybrid (RRF) | 57.7 | 84.6 | 92.3 | 81.4 | 89.7 | 0.735 |
| Hybrid + rerank | 79.5 | 93.6 | 98.7 | 90.4 | 96.2 | 0.862 |

### Three-system comparison

| Metric | Naive RAG (dense top-3, no refusal prompt) | Dense + grounded/refusing prompt | Hybrid + rerank + grounded prompt | Full agent |
|---|---|---|---|---|
| Correctness, all questions (%) | 58.7 | 78.3 | 87.0 | 91.3 |
| Correctness, answerable only (%) | 67.5 | 75.0 | 85.0 | 90.0 |
| Faithfulness (%) | 74.3 | 89.9 | 87.5 | 88.9 |
| Citation hit (gold page cited) (%) | n/a | 70.0 | 85.0 | 95.0 |
| Cited text contains answer (%) | n/a | 57.5 | 67.5 | 70.0 |
| Refusal precision (%) | 0.0 | 46.2 | 60.0 | 85.7 |
| Refusal recall (%) | 0.0 | 100.0 | 100.0 | 100.0 |
| False refusals (count) | 0 | 7 | 4 | 1 |
| Avg steps / question | 2.0 | 2.0 | 2.0 | 7.4 |
| Tool-call success (%) | - | - | - | 100.0 |
| Loop termination (%) | 100.0 | 100.0 | 100.0 | 100.0 |
| Degraded answers (LLM fell back to rules) | 0 | 0 | 0 | 0 |
| Latency p50 (ms) | 5 | 6 | 886 | 1516 |
| Latency p95 (ms) | 6 | 11 | 2637 | 4363 |
| Tokens / query (est.) | 811 | 1343 | 1390 | 3563 |
| Correct / n (95% Wilson interval) | 27/46 (44-72%) | 36/46 (64-88%) | 40/46 (74-94%) | 42/46 (80-97%) |
| Unanswerable questions refused (95% interval) | 0/6 (0-39%) | 6/6 (61-100%) | 6/6 (61-100%) | 6/6 (61-100%) |
| Refusals that were correct / all refusals | n/a (no refusals) | 6/13 | 6/10 | 6/7 |

*Naive RAG is not asked to cite (its citation metrics are n/a). Hybrid and the agent use the same citation parser and the same post-hoc attribution rule. Latency includes any client-side throttling and excludes cached calls; use a cold run for latency claims.*

### Correctness by question type (%)

| System | single | multihop | numerical | unanswerable | ambiguous |
|---|---|---|---|---|---|
| Naive RAG (dense top-3, no refusal prompt) | 83 (10/12) | 42 (5/12) | 60 (6/10) | 0 (0/6) | 100 (6/6) |
| Dense + grounded/refusing prompt | 100 (12/12) | 33 (4/12) | 80 (8/10) | 100 (6/6) | 100 (6/6) |
| Hybrid + rerank + grounded prompt | 100 (12/12) | 75 (9/12) | 70 (7/10) | 100 (6/6) | 100 (6/6) |
| Full agent | 100 (12/12) | 83 (10/12) | 80 (8/10) | 100 (6/6) | 100 (6/6) |

### Findings (generated from the run)

- All comparisons below use the **46 questions that every system completed** (40 answerable, 6 unanswerable).
- Paired, agent vs hybrid+rerank, all questions (46): agent right & hybrid+rerank wrong on 4; the reverse on 2 (exact sign test p=0.69) - no statistically detectable difference.
- Paired, agent vs hybrid+rerank, answerable questions only (40): agent right & hybrid+rerank wrong on 4; the reverse on 2 (exact sign test p=0.69) - no statistically detectable difference.
- Paired, hybrid+rerank vs dense+grounded prompt (isolates RETRIEVAL quality), all questions (46): hybrid+rerank right & dense+grounded prompt wrong on 5; the reverse on 1 (exact sign test p=0.22) - no statistically detectable difference.
- Paired, hybrid+rerank vs dense+grounded prompt (isolates RETRIEVAL quality), answerable questions only (40): hybrid+rerank right & dense+grounded prompt wrong on 5; the reverse on 1 (exact sign test p=0.22) - no statistically detectable difference.
- Paired, dense+grounded prompt vs naive RAG (isolates the grounded/refusing PROMPT), all questions (46): dense+grounded prompt right & naive RAG wrong on 10; the reverse on 1 (exact sign test p=0.01) - a statistically detectable difference.
- Paired, dense+grounded prompt vs naive RAG (isolates the grounded/refusing PROMPT), answerable questions only (40): dense+grounded prompt right & naive RAG wrong on 4; the reverse on 1 (exact sign test p=0.38) - no statistically detectable difference.
- Paired, agent vs naive RAG, all questions (46): agent right & naive RAG wrong on 16; the reverse on 1 (exact sign test p=0.00) - a statistically detectable difference.
- Paired, agent vs naive RAG, answerable questions only (40): agent right & naive RAG wrong on 10; the reverse on 1 (exact sign test p=0.01) - a statistically detectable difference.
- **multi-hop / comparison** (12 questions): agent 10/12 vs hybrid+rerank 9/12 (within one question - noise).
- **numerical** (10 questions): agent 8/10 vs hybrid+rerank 7/10 (within one question - noise).
- **single-fact** (12 questions): agent 12/12 vs hybrid+rerank 12/12 (within one question - noise).
- **tricky-wording** (6 questions): agent 6/6 vs hybrid+rerank 6/6 (within one question - noise).
- **unanswerable (refusal)** (6 questions): agent 6/6 vs hybrid+rerank 6/6 (within one question - noise).
- Cost of the agent: 7.4 graph steps and 3563 tokens per query vs 1390 for hybrid+rerank (2.6x); p95 latency 4363 ms vs 2637 ms (distorted by caching/throttling - see scripts/latency_bench.py).
- Refusal on unanswerable questions: Naive RAG recall 0% / precision 0% (0 false refusals); Dense + grounded/refusing prompt recall 100% / precision 46% (7 false refusals); Hybrid + rerank + grounded prompt recall 100% / precision 60% (4 false refusals); Full agent recall 100% / precision 86% (1 false refusals).

### What this run supports (generated)

- **ambiguous**: only 6 questions - too few for a per-type claim (report the count, not a percentage).
- **Refusal**: 6 unanswerable questions - too few to quote a refusal rate; report the count only.
- **Judge validation**: 20 hand-graded answers, 17 of them answerable - usable.
- **Agent vs hybrid+rerank (answerable, n=40)**: no detectable difference (p=0.69) - do not claim the agent is more accurate; the supported claim is its cost (2.6x tokens). Report the pair counts and the interval, not just the percentages.

**Judge vs. human:** 100% agreement, Cohen's kappa 1.0 on 20 hand-graded answers.
