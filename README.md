# FinGuardNet

FinGuardNet is a production-oriented baseline for a causal Graph Neural Network anti-money laundering
platform. It combines graph representation learning with causal reasoning so investigators can move
beyond pattern detection and ask counterfactual questions about suspicious transaction edges.

## What is included

- Synthetic AML graph generator with causal risk factors
- Dynamic transaction graph dataset builder for PyTorch Geometric
- Causal GNN model for edge risk scoring
- Counterfactual Edge Explainer for real-time "what-if" analysis
- FastAPI service for scoring and explanations
- Config-driven training and evaluation entrypoint
- Modern dashboard with SSE insights and streaming explain demos

## Architecture

1. Generate or ingest transactions and entity attributes.
2. Discover a causal graph over interpretable business features.
3. Train a graph neural network to score suspicious transaction edges.
4. Run counterfactual interventions on entity features and re-score the edge.
5. Return changed probability, causal rationale, and investigator-friendly explanation.

## Quick start

Install dependencies in a Python 3.10+ environment:

```bash
pip install -e .[dev]
```

Train on synthetic data:

```bash
python -m finguardnet.train --config configs/default.yaml
```

Start the API:

```bash
uvicorn finguardnet.api.app:app --reload
```

## Notes

- The current repository was empty, so this implementation creates a full project scaffold from
  scratch.
- The prompt received in this session appears truncated after "Data Collection Strategy". The code
  below implements the visible requirements and keeps each module replaceable once the remaining
  specification is provided.
