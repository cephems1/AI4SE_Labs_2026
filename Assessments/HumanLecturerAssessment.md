# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 4.5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: all are structure-oriented choices, that is allright; you may also be interested in CoT, ToT, think tags, few-shot

## Task 2
- Awarded: 0.5b
- Commentary: inference times not reported; I consider the visualisations in Task 4

## Task 3
- Awarded: 1b
- Commentary: this is basically a new metric for classification/retrieval tasks adapted for this particular situation, as far as I can tell? I have found several metrics/frameworks named PRISM, but none seems to be this one; at any rate, the metric proposal and reasoning is very nice and detailed

## Task 4
- Awarded: 2b
- Commentary: nice visualisations (consider violin plots e.g. for violin plots); good usage of statistical tests (it is good to consider parametrical tests first if they are applicable); nice discussion of limitations of the experiment

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: very elaborate network, 3 feedback loops are probably a record, they nicely progress from cheapt to expensive feedback; report nicely explains each agent, design tradeoffs; output document has nice extra features - introduction, glossary, detailed prioritization explanation, requirement categorization...; usage of map-reduce ('Send') is nice; filtering unknown IDs nicely prevents hallucinations (or bullshit, as 'ChatGPT is bullshit' paper states); is_grounded is a cool idea; great that you structure the code into several files, moreso if you had put each node into separate file
- Breakdown:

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

# Week 05 Designing
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: cool that you paid a great deal of attention to requirements analysis, grouping user stories, so that the later architecture exploration has much stronger and concise basis; same way, after architectures were proposed, you paid a lot of attention to stronger synthesis, by making comparisons across different aspects, and by creating the scoring matrix (at least the 'less obvious' gradings were explained, that is very cool touch); the 'one-sentence summary' concludes it nicely - that is something an ADR needs

## Task 2
- Awarded: 1.5b
- Commentary: so, I take it ADR-001 is for overall architecture, and others are for some concrete subparts/functionalities? that certainly enables delegation of different ADRs to different (subsets of) stakeholders; bit unusual, but as long everyone involved know to refer to a repository of ADRs rather than a single file, this can work; I can imagine the need for a process that would build a single PDF from all these MD sources for archival/processing/communication processes, but it enables nice modularization of work (that would especially work if several teams/companies were involved and microservices architectures was selected); 

## Task 3
- Awarded: 2b
- Commentary: no skill creation will probably enable 1:1 exact output as the full conversation, but good that you did not observe (noteworthy) quality drops in the output; even if so, the skill could be refined; but the less pressure on your involvement/prompt detail is exactly what we were going for - you walked a path once with all the hurdles and difficulties, now you should be able to reapeat it will much less effort; very cool that you created several skills for 'atomic' tasks - that way, you can perform them individually; also great that you enlisted additional files for the skills, e.g. templates; note that skills can also feature runnable code, e.g. for deterministic quality gates; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on

# Week 06 Implementation
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI commands are the most reasonable option here, so nice; cool that you also did the cleanup

## Task 2
- Awarded: 1b
- Commentary: AST-based chunking with length-based fallback with overlap is exactly the fitting approach here; great that you recognize the need for fallback despite no applicable instance in the example repository; note that non-code files might also be relevant and should not be excluded

## Task 3
- Awarded: 2b
- Commentary: cool that you made the comparison of embedder models to pick the fitting one; also cool that you took extra time to consider what to embed - you are right that e.g. LLM summaries would be computationally expensive; npy for storage is nice, the only cooller thing would be to have tried using a vector database

## Task 4
- Awarded: 0.5b
- Commentary: cosine for vector similarity is the default, but usually also the best, so nice; cool that you went an extra mile by considering search, ranking and filtering algorithms

## Task 5
- Awarded: 1b
- Commentary: cool that you went an extra mile by comparing all LLMs; also great that you analyse failing cases and recognize the causes for errors such as the 'silent conventions' (others point out contradicting code an in-code descriptions for one method)

## Bonus 1
- Awarded: 0b
- Commentary: nothing submitted

# Week 08 Dissecting
- Awarded: 4.25b out of 5b
- Commentary: task 6 - how does that prove spawning subagents?; task 8 - no conversation proving that the rule was applied

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.25b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 0b
