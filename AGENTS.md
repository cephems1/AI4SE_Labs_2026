# Repository instructions

## Repository structure

This repository is a portfolio of course assignments, not one application. Each `Week_*` directory contains separate tasks with their own requirements, code, input data, generated results, and reports. Treat the relevant `Task_N.md` as the specification for work in that task; do not assume there is a repository-wide runtime or shared dependency set.

Some multi-file areas:

- `Week_03_Prompting/Assignments/Task_3` evaluates natural-language-to-SQL predictions using Task 2's restaurant data and SQLite evaluator. `prism_metric.py` writes per-question and summary results under `results/`; reuse the Task 2 evaluator rather than duplicating its database setup.
- `Week_04_Requirements/Task_1` is a LangGraph requirements-refinement pipeline. `run.py` builds and invokes the graph; `requirements_network/graph.py` wires the stages, `nodes.py` implements them, and `prompts.py`, `schemas.py`, `config.py`, and `render.py` define model instructions, data shapes, configuration, and output. Keep role/model settings and loop limits in the central config rather than scattering them across stages.
- `Week_06_Implementation/Assignments/Task_1/AI4SE_Playground/playground` is a separate Python package. Its `playground/__init__.py` defines the public exports, the modules divide domain responsibilities, and `tests/` exercises the package.

## Build, test, and lint

There is no root-level build, lint, or unified test command. Python dependencies are task-specific; install a task's `requirements.txt` from that task directory when needed. The available unit tests use the standard-library `unittest` runner:

```sh
# PRISM metric tests
cd Week_03_Prompting/Assignments/Task_3
python -m unittest test_prism_metric.py

# Playground package tests
cd Week_06_Implementation/Assignments/Task_1/AI4SE_Playground/playground
python -m unittest discover -s tests

# One focused playground test module
python -m unittest tests.test_orders
```

The requirements-network runner is task-local:

```sh
cd Week_04_Requirements/Task_1
pip install -r requirements.txt
python run.py data/corpus
```

It writes to `output/` by default and requires `OPENAI_API_KEY` for a full run; keep credentials in a local environment or `.env`, never in tracked files. Use `python run.py --graph-only` to export the graph without running the model workflow.

## Repository conventions

- Keep changes scoped to the requested assignment. Preserve its required input/output formats and keep implementation, generated results, and report consistent with the task specification.
- Use the dependency file belonging to the task being changed; there is no root dependency manifest.
- The architecture work in `Week_05_Designing/adr/` uses one decision per `ADR-NNN-short-title.md`; numbers are not reused, and `adr/README.md` is the index. Keep accepted decisions intact and record changed decisions in a new ADR that supersedes the earlier one.
- Repository AI workflows are in `.github/skills/` and `.claude/skills/`. For architecture work, the Claude skills sequence requirements analysis, architecture comparison, then ADR writing; preserve traceability to the requirements, label assumptions, and continue existing notes/ADR numbering rather than starting a competing set.
