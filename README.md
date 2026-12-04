# LLM Evaluation Lab

[![Live Demo](https://img.shields.io/badge/Live_Demo-Launch_EvalPulse-5965B0?style=for-the-badge)](https://vivekiitb2708.github.io/llm-evaluation-lab-v2/web/)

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

## EvalPulse — interactive browser studio

100-case strict exact-match dashboard, category-filtered question playground, JSON response import and report export. The 80/100 default fixture is synthetic, not measured LLM performance. Original evaluator, MIT license and attribution preserved.

The responsive website includes animated graphics, charts or evaluation bars, hover transitions and reduced-motion support. It is an AI-assisted educational implementation; no backend or API keys are required.

From the repository root, run `python -m http.server 8001 --bind 127.0.0.1` and open [http://127.0.0.1:8001/web/](http://127.0.0.1:8001/web/). Enable GitHub Pages from main / (root) in Settings → Pages to publish the live demo.

Run `node web/test.js` with Node.js 22 and Python installed. CI checks the original Python tests and the browser logic on Windows and Ubuntu. This is logic-level verification, not full browser interaction testing.
