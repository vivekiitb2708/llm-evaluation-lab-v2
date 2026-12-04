# LLM Evaluation Lab

[![Python Tests](https://github.com/vivekiitb2708/llm-evaluation-lab-v2/actions/workflows/portfolio-tests.yml/badge.svg)](https://github.com/vivekiitb2708/llm-evaluation-lab-v2/actions/workflows/portfolio-tests.yml)

Maintained by Vivek Kumar Verma.

A Python project that checks predefined AI responses against
expected answers and instruction-following rules.

## What it does

- Loads test cases from dataset.json.
- Checks reasoning answers against expected answers.
- Checks whether code responses follow basic constraints.
- Prints pass/fail results and an overall score.

Currently uses mock responses, not a live AI model.

## How to run

Install Python 3, download this repository, and run this command
from the folder containing evaluator.py and dataset.json:

```bash
python evaluator.py
```

## Source attribution

The initial code and dataset were copied from
[Ricky Raushan’s LLM Reasoning Benchmark](https://github.com/raushanonig-stack/llm-reasoning-benchmark).

The original MIT license and copyright notice are preserved
in the LICENSE file.

## My contributions

- Set up this repository under my GitHub account.
- Updated the README with usage instructions and attribution.

The original evaluator remains unchanged; the separate extension below adds functionality.

## December 2026 extension

AI-assisted extension: `benchmark_v2.py` generates 100 templated cases across five categories and scores supplied JSON responses using strict exact match. Reports include category counts and missing/mismatch reasons. The default run uses synthetic responses, not measured model performance. Export prompts with `python benchmark_v2.py --export-prompts --output prompts.json`; collect responses separately and run `python benchmark_v2.py --responses responses.json`. Eight unit tests are provided. No live API or code execution. The original source and license remain intact.


## Continuous integration

A successful GitHub Actions workflow run has been verified. See the status badge above for the latest run. Synthetic data and tests do not establish production performance.
