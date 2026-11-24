# Assessment by laguna-s-2.1

# Week 03 Prompting
- Awarded: 4b out of 5b
- Commentary: The student demonstrated strong analytical and engineering work on Tasks 3 and 4, delivering a novel PRISM metric with full implementation and tests, plus a rigorous statistical comparison with figures and significance tests. Tasks 1 and 2 were delivered with solid core artifacts (well-structured prompts and prediction files) but both miss explicitly required sub-deliverables: the Task 1 rationale report is essentially absent, and Task 2 omits the required visualization and inference-time measurements. The four PNG figures in Task 4 could not be viewed directly but were judged from the analysis code and the detailed report text.

## Task 1
- Awarded: 0.5b   (max 1b)
- Commentary: Three correct prompting frameworks were selected (APE, ERA, CRISP — none are ROSES or zero-shot), and the three prompts in prompts.md are well structured: each follows the proper framework component order (APE: Action→Purpose→Expectation, ERA: Expectation→Role→Action, CRISP: Context→Role→Instructions→Specifics→Parameters), references the correct data files, and specifies the CSV format and SQL dialect placeholder. However, the required report (report.md) is a single line ("all the frameworks were selected from provided website frompting.com"). It does not explain why each framework was chosen, and the "what do you expect from it" rationale lives only in the inline EXPECTATION/PURPOSE prompt sections rather than being argued in the report. The prompt formulation alone earns half credit.

## Task 2
- Awarded: 0.5b   (max 1b)
- Commentary: Three prediction files were produced (155 rows each for APE, ERA, and CRISP) with the natural_text,sql_query schema, and the brief report (metrics_comparison.md) includes a results table and a short comparison of how each prompt behaved. All three scored 43/155 (27.74%) on exact execution accuracy. However, two explicitly required elements are missing: no visualization accompanies the Task 2 report (the figures are deferred to Task 4), and inference times were not measured — the report itself states "no inference-time measurements are included in the prediction CSV files." Core predictions and comparison are solid, but the missing visualization and timings prevent full credit.

## Task 3
- Awarded: 1b   (max 1b)
- Commentary: The student proposed PRISM (Projection-Robust Intersection Set Match), a partial-credit, column-order-agnostic execution metric that aligns gold and predicted columns by content and combines RowF1 with ColF1. The implementation (prism_metric.py) is well documented, reuses the Task 2 database loader for consistency, and is covered by unit tests (test_prism_metric.py) for edge cases including empty results, column permutation, and SELECT * penalties. The report defends the metric's properties in a table, honestly states its limitations, explains why it complements (rather than replaces) exact execution accuracy, and shows how it differentiates the three prompts (APE 0.624, ERA 0.509, CRISP 0.557) where the original metric ties them. Results are stored in prism_per_question.csv and prism_summary.json. Complete and original.

## Task 4
- Awarded: 2b   (max 2b)
- Commentary: The analysis (analysis.py) runs paired, non-parametric significance tests (Friedman omnibus, Wilcoxon, sign-flip permutation, McNemar, Cochran's Q) with bootstrap confidence intervals and Holm correction, then breaks results down by question category, distractor noise level, and SQL-feature adoption. The report (349 lines) covers headline results with CIs, statistical verdicts, error-type analysis, and dedicated sections on the prompt, the model, and the coding agent as factors, plus threats to validity. Four figures are generated (overall metrics, RowF1 by category, RowF1 by noise, per-question heatmap); the PNG files could not be viewed directly but the generating matplotlib code and the report's descriptions confirm they display the intended content. Conclusions are well supported: APE > CRISP > ERA on PRISM/RowF1 (not significant under EX), with the street-level category driving most of the gap. Thorough and complete.
