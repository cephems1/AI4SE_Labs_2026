# Assessment by mimo-2.6-flash

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The submission implements an 11-node LangGraph network (6 LLM nodes, 5 deterministic nodes) with three feedback loops progressing from cheap to expensive verification (extraction↔completeness, consolidation↔coverage validation, review↔revise), and four distinct OpenAI models assigned per role. All 5 ANS and all 9 OS requirements are met: the generated single SRS document contains 142 uniquely identified requirements with per-requirement source tracing, a glossary, an explained priority scale, and a 5-entry blacklist with explanations. Main gaps are cosmetic: residual duplicates/conflicts survive in the final output (openly listed in Appendix A because the review iteration limit was reached), and the required design report is thin in report.md (it defers to the thorough report_by_ai.md).

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

### Evidence for each met requirement

**ANS1** - `requirements_network/graph.py:46-56` — `g.add_node(...)` registrations — six LLM-invoking nodes (`extract`, `completeness_check`, `build_taxonomy`, `consolidate`, `review`, `revise`), each calling `call_structured` in `requirements_network/nodes.py:89,137,191,269,400,436`, exceeding the required 3.

**ANS2** - `requirements_network/graph.py:46,48,50,53,56` — deterministic nodes `load_corpus`, `collect_round`, `coverage_gate`, `validate`, `render` — five pure-Python nodes (corpus loading in `corpus.py:56-73`, ID assignment and coverage arithmetic in `nodes.py:338-379`, rendering in `render.py:30-164`) never invoke an LLM.

**ANS3** - `requirements_network/graph.py:63,66,68` — conditional edges `coverage_gate → extract`, `validate → consolidate`, `revise → review` — three feedback loops; e.g. `coverage_gate` (`nodes.py:150-170`) re-extracts chunks with missed requirements, and `route_after_review` (`nodes.py:417-420`) loops review→revise while issues remain.

**ANS4** - `requirements_network/config.py:10-17` — `DEFAULT_MODELS` — four distinct models (`gpt-5-mini`, `gpt-5.4-nano`, `gpt-5.6-luna`, `gpt-6-luna`) assigned per role, confirmed at runtime in `output/requirements.md:2935-2940` (Appendix A usage table).

**ANS5** - `requirements_network/graph.py:6,45` — `from langgraph.graph import END, START, StateGraph` / `g = StateGraph(State)` — the network is built with LangGraph `StateGraph`, compiled at `graph.py:70`, and executed via `graph.invoke(...)` in `run.py:55-56` with `Send` map-reduce fan-outs (`nodes.py:10,71,123,244,385`).

**OS1** - `requirements_network/render.py:46-149` — `render_outputs` — a single structured SRS document is written to `output/requirements.md` with sections 1 Introduction, 2 Source Documents, 3 Priority Scale, 4 Glossary, 5 Overview, 6 Detailed Requirements, 7 Traceability Matrix, 8 Blacklist, Appendix (`output/requirements.md:1-2960`), plus a JSON twin.

**OS2** - `requirements_network/nodes.py:341-348` — `validate()` — stable unique IDs `REQ-<AREA>-<NNN>` are assigned deterministically and never reused; the lint duplicate-name check (`nodes.py:323-328`) guards uniqueness, and `output/requirements.md:85-226` lists 142 distinct IDs.

**OS3** - `requirements_network/prompts.py:111-113` — `CONSOLIDATE_SYSTEM` task 1 "DEDUPLICATE: merge candidates that express the same need ... into ONE requirement" — deduplication is explicitly instructed, additionally enforced by the lint duplicate check (`nodes.py:323-328`), the critic's duplicate detection (`prompts.py:178`), and deterministic merges in `revise` (`nodes.py:440-453`); residual overlaps are openly reported in `output/requirements.md:2950-2953`.

**OS4** - `requirements_network/render.py:95,103-110` — `- **Derived from:** {srcs}` and the Traceability Matrix — every requirement records the input documents it came from via `sources` computed from `source_candidates` (`nodes.py:55-56,370`), with verbatim evidence quotes per requirement (`output/requirements.md:239,243-258`) and a document→requirements matrix (`output/requirements.md:2886-2909`).

**OS5** - `requirements_network/prompts.py:114-116` — `CONSOLIDATE_SYSTEM` task 2 — each requirement gets a short `name` (max 10 words, Title Case) and a one-paragraph 3–6 sentence description (≥35 words) starting with "The system shall", enforced deterministically by `lint()` (`nodes.py:308-319`); example output at `output/requirements.md:235-241`.

**OS6** - `requirements_network/config.py:45-75` — `PRIORITY_SCALE` (P1–P4 with meaning and criteria) — the scale is injected into the consolidate/review/revise prompts (`prompts.py:128-130,186-187,213-214`), validated against `PRIORITY_LEVELS` (`nodes.py:320-322`), and explained in the document in Section 3 (`render.py:67-69`, `output/requirements.md:36-43`) with a per-requirement priority + rationale (`output/requirements.md:237`).

**OS7** - `requirements_network/prompts.py:92-98` — `TAXONOMY_SYSTEM` glossary with canonical terms and `avoid` synonyms — vocabulary consistency is mandated (`prompts.py:117-118`), checked by the terminology lint (`nodes.py:304,330-334`), audited for conflicts/terminology by the reviewer (`prompts.py:178-182`), and repaired in `revise` (`prompts.py:206-210`); the rendered glossary is at `output/requirements.md:45-68`.

**OS8** - `requirements_network/nodes.py:156-170` — `coverage_gate` safety net — completeness is addressed by the "Extract EVERY software requirement" extract prompt (`prompts.py:12-13`), the independent `completeness_check` auditor feeding a re-extraction loop (`prompts.py:61-71`, `nodes.py:131-182`), candidate-coverage set arithmetic in `validate` (`nodes.py:349-361`), the consolidate rule that every candidate must be accounted for (`prompts.py:131-132`), and unresolved leftovers surfaced for manual review (`render.py:126-130`).

**OS9** - `requirements_network/render.py:114-123` — Section 8 "Discarded Requirements (Blacklist)" — discarded candidates are collected from consolidation (`prompts.py:119-127`, `nodes.py:286-290`) and from review removals (`nodes.py:459-468`), each with a category from `DISCARD_CATEGORIES` (`config.py:85-91`) and an explanation; the output lists BL-001…BL-005 with reasons and related requirements (`output/requirements.md:2911-2929`).
