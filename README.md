# metaflow-sandbox

> **End-to-end Metaflow training pipeline with observability + a Claude debugging companion.**

[Metaflow](https://metaflow.org) is Netflix's open-source framework for data scientists and ML engineers. Most candidates targeting an ML platform role at Netflix have done some MLflow or PyTorch Lightning; few have actually used the platform Netflix itself built. This repo demonstrates an end-to-end Metaflow flow — training, evaluation, model registry, and a debugging companion skill that helps when runs fail.

## What you get

1. A real `training_flow.py` that ingests a public dataset, trains a baseline model, evaluates, and registers the artifact.
2. A `feature_pipeline.py` showing how to factor features as Metaflow steps with caching across runs.
3. A `parallel_eval.py` showing Metaflow's `foreach` to run model evaluation across hyperparameter configurations in parallel.
4. A **Claude skill** (`.claude/skills/metaflow-troubleshooter.md`) that ingests a failed-run output + the relevant flow source and produces a diagnosis with concrete next steps.
5. Local + AWS Batch run instructions.

## Why this exists

ML platforms get judged on two things: how fast a new ML practitioner can ship a model, and how observable the platform is when things go sideways. The flow + skill combo demonstrates both: a clean local-to-cloud journey for a practitioner, and an AI-assisted on-call experience for the operator.

## Quickstart

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Run locally
python flows/training_flow.py run

# Show the flow graph
python flows/training_flow.py show

# Resume from a failed step
python flows/training_flow.py resume

# Inspect a past run
python flows/training_flow.py logs <run-id>/<step>
```

## Project layout

```
flows/
  training_flow.py        # The end-to-end training flow
  feature_pipeline.py     # Feature engineering as a Metaflow flow
  parallel_eval.py        # Hyperparameter sweep using foreach
.claude/skills/
  metaflow-troubleshooter.md  # The companion skill
data/                     # (gitignored) downloaded datasets
artifacts/                # (gitignored) registered models
```

## The Claude Skill

When a Metaflow run fails, the operator pastes the run logs (or a portion of them) and the relevant step source into a Claude conversation. The `metaflow-troubleshooter` skill:

- Identifies the Metaflow-specific failure pattern (S3 IAM, decorator misconfig, OOM in a `@batch`-decorated step, dependency mismatch between local + remote envs).
- Generates a ranked diagnosis: most-likely cause → second-most-likely → less-likely.
- Provides the concrete fix for the most-likely cause (the command, the IAM policy change, the `@resources` change).
- Suggests follow-up investigation if the run was non-deterministic.

This is faster + more useful than reading the raw Metaflow exception trace.

## Status

🟡 Skill is functional; flows are scaffolded. Real datasets + AWS Batch execution are work-in-progress.

## License

MIT
