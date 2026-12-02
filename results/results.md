<!-- fingerprint: {"code": "657e666023", "golden": "e43eac7d59", "id": "d721150aba", "index": "8f89b137e4", "models": "groq:openai/gpt-oss-120b + control groq:openai/gpt-oss-20b | judge groq:openai/gpt-oss-20b", "n_chunks": 4641, "n_golden": 92} -->
*fingerprint `d721150aba`: golden `e43eac7d59` (92 questions), index `8f89b137e4` (4641 chunks), code `657e666023`, models `groq:openai/gpt-oss-120b + control groq:openai/gpt-oss-20b | judge groq:openai/gpt-oss-20b`*

*48 questions in this generation evaluation (the retrieval ablation uses all 78 answerable golden questions). Generator: `groq:openai/gpt-oss-120b`; judge: `groq:openai/gpt-oss-20b`; retrieval: `st:BAAI/bge-small-en-v1.5 + BM25 + cross-encoder:cross-encoder/ms-marco-MiniLM-L-6-v2; store=chroma`; graph engine: `langgraph`.*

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
| Correctness, all questions (%) | 54.2 | 79.2 | 85.4 | 91.7 |
| Correctness, answerable only (%) | 68.4 | 73.7 | 81.6 | 89.5 |
| Faithfulness (%) | 73.3 | 86.5 | 86.8 | 89.5 |
| Citation hit (gold page cited) (%) | n/a | 65.8 | 86.8 | 89.5 |
| Cited text contains answer (%) | n/a | 55.3 | 65.8 | 65.8 |
| Refusal precision (%) | 0.0 | 62.5 | 76.9 | 76.9 |
| Refusal recall (%) | 0.0 | 100.0 | 100.0 | 100.0 |
| False refusals (count) | 0 | 6 | 3 | 3 |
| Avg steps / question | 2.0 | 2.0 | 2.0 | 8.9 |
| Tool-call success (%) | - | - | - | 100.0 |
| Loop termination (%) | 100.0 | 100.0 | 100.0 | 100.0 |
| Degraded answers (LLM fell back to rules) | 0 | 0 | 0 | 0 |
| Latency p50 (ms) | 12 | 12 | 4612 | 10253 |
| Latency p95 (ms) | 40 | 5777 | 16736 | 69322 |
| Tokens / query (est.) | 812 | 1526 | 1562 | 4407 |
| Correct / n (95% Wilson interval) | 26/48 (40-67%) | 38/48 (66-88%) | 41/48 (73-93%) | 44/48 (80-97%) |
| Unanswerable questions refused (95% interval) | 0/10 (0-28%) | 10/10 (72-100%) | 10/10 (72-100%) | 10/10 (72-100%) |
| Refusals that were correct / all refusals | n/a (no refusals) | 10/16 | 10/13 | 10/13 |

*Naive RAG is not asked to cite (its citation metrics are n/a). Hybrid and the agent use the same citation parser and the same post-hoc attribution rule. Latency includes any client-side throttling and excludes cached calls; use a cold run for latency claims.*

### Correctness by question type (%)

| System | single | multihop | numerical | unanswerable | ambiguous |
|---|---|---|---|---|---|
| Naive RAG (dense top-3, no refusal prompt) | 90 (9/10) | 42 (5/12) | 60 (6/10) | 0 (0/10) | 100 (6/6) |
| Dense + grounded/refusing prompt | 100 (10/10) | 33 (4/12) | 80 (8/10) | 100 (10/10) | 100 (6/6) |
| Hybrid + rerank + grounded prompt | 100 (10/10) | 67 (8/12) | 80 (8/10) | 100 (10/10) | 83 (5/6) |
| Full agent | 100 (10/10) | 75 (9/12) | 90 (9/10) | 100 (10/10) | 100 (6/6) |

### Findings (generated from the run)

- All comparisons below use the **48 questions that every system completed** (38 answerable, 10 unanswerable).
- Paired, agent vs hybrid+rerank, all questions (48): agent right & hybrid+rerank wrong on 5; the reverse on 2 (exact sign test p=0.45) - no statistically detectable difference.
- Paired, agent vs hybrid+rerank, answerable questions only (38): agent right & hybrid+rerank wrong on 5; the reverse on 2 (exact sign test p=0.45) - no statistically detectable difference.
- Paired, hybrid+rerank vs dense+grounded prompt (isolates RETRIEVAL quality), all questions (48): hybrid+rerank right & dense+grounded prompt wrong on 4; the reverse on 1 (exact sign test p=0.38) - no statistically detectable difference.
- Paired, hybrid+rerank vs dense+grounded prompt (isolates RETRIEVAL quality), answerable questions only (38): hybrid+rerank right & dense+grounded prompt wrong on 4; the reverse on 1 (exact sign test p=0.38) - no statistically detectable difference.
- Paired, dense+grounded prompt vs naive RAG (isolates the grounded/refusing PROMPT), all questions (48): dense+grounded prompt right & naive RAG wrong on 13; the reverse on 1 (exact sign test p=0.00) - a statistically detectable difference.
- Paired, dense+grounded prompt vs naive RAG (isolates the grounded/refusing PROMPT), answerable questions only (38): dense+grounded prompt right & naive RAG wrong on 3; the reverse on 1 (exact sign test p=0.62) - no statistically detectable difference.
- Paired, agent vs naive RAG, all questions (48): agent right & naive RAG wrong on 18; the reverse on 0 (exact sign test p=0.00) - a statistically detectable difference.
- Paired, agent vs naive RAG, answerable questions only (38): agent right & naive RAG wrong on 8; the reverse on 0 (exact sign test p=0.01) - a statistically detectable difference.
- **multi-hop / comparison** (12 questions): agent 9/12 vs hybrid+rerank 8/12 (within one question - noise).
- **numerical** (10 questions): agent 9/10 vs hybrid+rerank 8/10 (within one question - noise).
- **single-fact** (10 questions): agent 10/10 vs hybrid+rerank 10/10 (within one question - noise).
- **tricky-wording** (6 questions): agent 6/6 vs hybrid+rerank 5/6 (within one question - noise).
- **unanswerable (refusal)** (10 questions): agent 10/10 vs hybrid+rerank 10/10 (within one question - noise).
- Cost of the agent: 8.9 graph steps and 4407 tokens per query vs 1562 for hybrid+rerank (2.8x); p95 latency 69322 ms vs 16736 ms (distorted by caching/throttling - see scripts/latency_bench.py).
- Refusal on unanswerable questions: Naive RAG recall 0% / precision 0% (0 false refusals); Dense + grounded/refusing prompt recall 100% / precision 62% (6 false refusals); Hybrid + rerank + grounded prompt recall 100% / precision 77% (3 false refusals); Full agent recall 100% / precision 77% (3 false refusals).

### What this run supports (generated)

- **ambiguous**: only 6 questions - too few for a per-type claim (report the count, not a percentage).
- **Refusal**: 10 unanswerable questions - enough to report a rate with its interval.
- **Judge validation**: 20 hand-graded answers, 17 of them answerable - usable.
- **Agent vs hybrid+rerank (answerable, n=38)**: no detectable difference (p=0.45) - do not claim the agent is more accurate; the supported claim is its cost (2.8x tokens). Report the pair counts and the interval, not just the percentages.

**Judge vs. human:** 100% agreement, Cohen's kappa 1.0 on 20 hand-graded answers.
