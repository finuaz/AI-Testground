# AI Testground

> A quality engineering framework for AI-powered applications.

AI Testground provides a structured environment for validating AI systems through automated functional, regression, performance, and LLM evaluation testing.

Built around Playwright, Ollama, k6, and DeepEval, it helps engineers verify application behavior, response quality, consistency, latency, and reliability through reproducible test suites.

![GitHub Actions](...)
![Playwright](...)
![TypeScript](...)
![Python](...)
![DeepEval](...)
![Ollama](...)
![Docker](...)
![License](...)

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Why AI Testground?](#-why-ai-testground)
- [Key Features](#-key-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Running Tests](#-running-tests)
- [Performance Testing](#-performance-testing)
- [LLM Evaluation](#-llm-evaluation)
- [Reports](#-reports)
- [Continuous Integration](#-continuous-integration)
- [Roadmap](#-roadmap)
- [Contributing](#-contributing)
- [License](#-license)

## ✨ Overview

Traditional QA tools excel at testing web and mobile applications, but evaluating Large Language Models introduces additional challenges, such as:

- Response inconsistency
- Hallucinations and factual inaccuracies
- Prompt regressions
- Context and relevance failures
- PII leakage
- Performance degradation under load

AI Testground addresses these challenges through a reusable testing framework that combines automated functional testing, API validation, performance benchmarking, and LLM-as-a-Judge evaluation.

The framework follows a local-first development approach using Ollama, while remaining extensible to cloud-hosted LLM providers.

## 🎯 Why AI Testground?

Modern AI applications require more than checking whether an API returns a successful response.

This project demonstrates practical quality engineering techniques for AI-powered applications, including:

- Detecting prompt regressions
- Validating structured responses
- Evaluating response correctness and relevance
- Measuring latency and throughput
- Testing response consistency
- Identifying potentially sensitive information leakage
- Building reproducible automated test suites
- Integrating AI testing into CI/CD pipelines

The project serves both as a learning platform and a reusable QA framework for AI applications.

## ✨ Key Features

### Functional Testing

- Prompt validation
- API endpoint testing
- Response schema validation
- Error handling verification
- Automated browser testing with Playwright

### LLM Quality Evaluation

- LLM-as-a-Judge evaluation
- Custom evaluation metrics using DeepEval
- Correctness and relevancy assessment
- Clarity and professionalism assessment
- PII leakage evaluation
- Metric calibration against manually defined expected judgments
- Local LLM evaluation using Ollama

### Performance Testing

- Response latency measurement
- Concurrent request testing
- Load testing with k6
- Throughput and error-rate analysis

### Engineering

- Playwright test framework
- Python-based LLM evaluation
- Docker support
- GitHub Actions CI/CD
- Reusable test suites and evaluation metrics

## 🛠 Tech Stack

| Category | Technologies |
|---|---|
| Languages | TypeScript, Python |
| Browser Automation | Playwright |
| Test Framework | pytest |
| LLM Evaluation | DeepEval |
| Evaluation Approach | LLM-as-a-Judge, GEval |
| AI Runtime | Ollama |
| Local LLM | Gemma 3 4B (`gemma3:4b`) |
| Performance Testing | k6 |
| Containerization | Docker |
| CI/CD | GitHub Actions |

## 📁 Project Structure

```text
AI-Testground/
│
├── tests/                  # Playwright automated tests
├── models/                 # Model-related resources
├── performance/            # k6 performance tests
├── utils/                  # Shared utilities
├── docker/                 # Docker configuration
│
├── deepeval/               # LLM evaluation and calibration
│   ├── test_metric_calibration.py
│   └── metrics/
│       ├── correctness_metric.py
│       ├── professionalism_metric.py
│       ├── claritymetric.py
│       ├── pii_leakage_metric.py
│       └── relevancy_metric.py
│
├── reports/                # Generated test and evaluation reports
│   └── metric_calibration.md
│
├── .github/                # GitHub Actions workflows
├── README.md
└── ...
```

*Note: This is a representative structure. Existing folders and filenames may differ as the project evolves.*

## 🚀 Getting Started

### Prerequisites

- Python
- Node.js and npm
- Docker (optional)
- Ollama
- k6

### Local LLM Setup

Install Ollama and pull the evaluation model:

```bash
ollama pull gemma3:4b
```

Verify that the model is available:

```bash
ollama list
```

### Python Environment

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install project dependencies using the project's dependency configuration.

## 🧪 Running Tests

### Playwright Tests

```bash
npx playwright test
```

Generate and view the HTML report:

```bash
npx playwright show-report
```

### DeepEval Metric Calibration

Run the calibration suite:

```bash
pytest deepeval/test_metric_calibration.py -s
```

The `-s` option displays evaluation output, including metric scores, thresholds, judgments, and evaluation reasons.

Make sure Ollama is running and the configured model is available before executing the evaluation.

## ⚡ Performance Testing

Performance tests are implemented using k6.

The framework evaluates:

- Response time
- Requests per second
- Throughput
- Error rate
- Concurrent request handling

Run an individual performance test using:

```bash
k6 run performance/<test-file>.js
```

Replace the placeholder with the relevant test script.

## 🧠 LLM Evaluation

AI Testground uses DeepEval to evaluate LLM response quality through custom metrics and an LLM-as-a-Judge approach.

Current evaluation dimensions include:

| Metric | Purpose |
|---|---|
| Correctness | Evaluates factual and expected-answer correctness |
| Relevancy | Measures how relevant an answer is to the input |
| Clarity | Evaluates how clearly an answer is communicated |
| Professionalism | Assesses the professionalism of the response |
| PII Leakage | Identifies potential exposure of sensitive information |

### Metric Calibration

The calibration suite uses manually authored test cases with expected judgments to compare against the results produced by the evaluation metrics.

This helps identify:

- Unexpected metric judgments
- Ambiguous evaluation criteria
- Potential weaknesses in metric definitions
- Opportunities to improve evaluation reliability

The current calibration experiment uses Gemma 3 4B through Ollama as its judge model.

## 📊 Reports

AI Testground produces reports for different testing activities.

### Playwright Reports

Playwright generates HTML reports after test execution.

View the report using:

```bash
npx playwright show-report
```

### LLM Metric Calibration Report

<mark>**Calibration report:** [`reports/metric_calibration.md`](reports/metric_calibration.md)</mark>

The calibration report is generated when the DeepEval calibration suite runs.

It contains:

- Experiment and environment information
- Judge model information
- Expected versus observed judgments
- Metric scores and thresholds
- Evaluation reasons
- Calibration mismatches requiring investigation

To regenerate a clean report with the current append-based implementation, remove the previous report before running the suite:

```powershell
Remove-Item reports/metric_calibration.md -ErrorAction SilentlyContinue

pytest deepeval/test_metric_calibration.py -s
```

### k6 Performance Results

k6 provides performance metrics including:

- Response time
- Requests per second
- Error rate
- Throughput

Future iterations will introduce consolidated reporting, historical comparisons, and evaluation trend analysis.

## ⚙️ Continuous Integration

GitHub Actions is used to automate testing workflows.

The project includes CI/CD integration for automated test execution and validation.

Future improvements will extend CI coverage to LLM evaluation and performance testing where the execution environment supports the required models and infrastructure.

## 🛣 Roadmap

### Implemented

- [x] Playwright automation
- [x] Ollama integration
- [x] Docker support
- [x] GitHub Actions integration
- [x] k6 performance testing
- [x] DeepEval integration
- [x] Custom LLM evaluation metrics
- [x] Initial metric calibration suite
- [x] Markdown calibration reporting

### Planned

- [ ] JSON Schema validation
- [ ] Multi-model evaluation and comparison
- [ ] Prompt dataset management
- [ ] Human evaluation and metric validation
- [ ] Improved calibration dataset
- [ ] Automated evaluation dashboards
- [ ] Cloud LLM support
- [ ] Security and prompt injection testing
- [ ] RAG evaluation with RAGAS
- [ ] LLM observability with Langfuse

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

Feel free to open an issue or submit a pull request.

## 📄 License

See the repository's license file for details.

---

<!-- To activate the virtual environment in PowerShell:
.\.venv\Scripts\Activate.ps1
-->