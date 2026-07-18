# Search, Retrieval, & Recommendation Systems
A comprehensive tutorial series on building recommendation systems from scratch, covering fundamental algorithms to modern deep learning approaches.

[![Made with Python](https://img.shields.io/badge/Made%20with-Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Built with Jupyter](https://img.shields.io/badge/Built%20with-Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)](https://jupyter.org/)
[![RecSys Series](https://img.shields.io/badge/Read%20the-RecSys%20Series-FF6719?style=flat-square&logo=substack&logoColor=white)](https://gradientascent101.substack.com/t/recsys-series)
[![Companion to](https://img.shields.io/badge/Companion%20to-AI--Powered%20Search%20(Manning)-critical?style=flat-square)](https://www.manning.com/books/ai-powered-search)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square)](#-contributing)
[![License](https://img.shields.io/badge/License-see%20LICENSE-lightgrey?style=flat-square)](LICENSE)

This repository contains hands-on implementations accompanying the [RecSys Series](https://gradientascent101.substack.com/t/recsys-series). Each notebook is self contained and provides a complete implementation from first principles with practical code, making it ideal for ML engineers who want to go beyond theory and build real systems.

> 📌 **New here?** Jump to [Getting Started](#-getting-started) to run your first notebook in a few minutes, or see [What You'll Learn](#-what-youll-learn) for a concept-by-concept breakdown.

---

## 📖 Table of Contents

- [What You'll Learn](#-what-youll-learn)
- [Repository Structure](#-repository-structure)
- [Getting Started](#-getting-started)
- [How to Use This Repository](#-how-to-use-this-repository)
- [Roadmap](#-roadmap)
- [Utilities](#-utilities)
- [Companion Resources](#-companion-resources)
- [Contributing](#-contributing)
- [FAQ](#-faq)
- [License](#-license)
- [Acknowledgments](#-acknowledgments)
- [Support This Project](#-support-this-project)

---

## What You'll Learn

| Notebook | Core Concepts |
|---|---|
| **01 · Vectors & Text Similarity** | Turning text into vectors, sparse vs. dense representations, cosine similarity |
| **02 · Controlling Relevance** | TF-IDF, BM25, and how to tune ranking & boosting functions |
| **03 · Crowdsourced Relevance** | User signals, reflected intelligence, and signals-boosting from real behavioral data |
| *…and more each month* | See the full [Roadmap](#-roadmap) for what's coming next |

---

## Repository Structure

```text
AI-Powered-Search/
│
├── utilities/                             # Shared helper functions used across notebooks
│                                           # (e.g. data loading, preprocessing, scoring/plotting helpers)
│
├── 01_vectors_and_text_similarity.ipynb   # Embeddings, vector spaces & similarity metrics
├── 02_controlling_relevance.ipynb         # Relevance scoring, ranking & boosting
├── 03_crowdsourced_relevance.ipynb        # Signals, reflected intelligence & crowdsourcing
│
├── LICENSE
└── README.md
```

---

## Getting Started

### Prerequisites

- **Python 3.9+**
- **Jupyter Notebook** or **JupyterLab** (or the Jupyter extension for VS Code)
- **Git**

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/AI-Powered-Search.git
cd AI-Powered-Search

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch Jupyter
jupyter notebook
```

> **Tip:** Each notebook is self-contained and installs any extra packages it needs in its first cell. If you'd rather set up everything in one step, run `pip freeze > requirements.txt` after your first full run-through so the environment is captured for next time.

---

## How to Use This Repository

1. **Read (optional, but recommended)** — start with the matching post in the [RecSys Series](https://gradientascent101.substack.com/t/recsys-series) for the intuition behind the code.
2. **Run** — open the numbered notebook and execute the cells top to bottom.
3. **Experiment** — swap in your own dataset, tune the scoring functions, watch the results change. That feedback loop is the fastest way to internalize relevance tuning.
4. **Go deeper** — for the full theoretical treatment, see [*AI-Powered Search*](https://www.manning.com/books/ai-powered-search) (Manning Publications).

Notebooks are numbered for a reason: each builds on ideas introduced in the last, so working through them in order will make the most sense — though every notebook is also written to stand on its own.

---

## Roadmap

**Available now**

| # | Notebook | Core Idea |
|---|---|---|
| 01 | [Vectors & Text Similarity](01_vectors_and_text_similarity.ipynb) | Embeddings, cosine similarity, sparse vs. dense vectors |
| 02 | [Controlling Relevance](02_controlling_relevance.ipynb) | TF-IDF, BM25 & tuning ranking/boosting functions |
| 03 | [Crowdsourced Relevance](03_crowdsourced_relevance.ipynb) | User signals, reflected intelligence & signals boosting |

**Coming soon**

<details>
<summary>See the planned roadmap (follows Parts 2–4 of <em>AI-Powered Search</em>)</summary>
<br>

| # | Notebook | Core Idea | Book Ch. |
|---|---|---|---|
| 04 | Knowledge Graph Learning | Building & traversing semantic knowledge graphs | 5 |
| 05 | Domain-Specific Language | Query intent classification & phrase detection | 6 |
| 06 | Semantic Query Intent | End-to-end semantic search pipelines | 7 |
| 07 | Signals-Boosting Models | Normalizing & combining behavioral signals | 8 |
| 08 | Personalized Search | Collaborative filtering & embedding-based personalization | 9 |
| 09 | Learning to Rank | Judgment lists, feature engineering & LTR models | 10 |
| 10 | Click Models | Turning clicks into training data automatically | 11 |
| 11 | Active Learning & Ranking Bias | Overcoming presentation & position bias | 12 |
| 12 | Dense Vector Search | Transformer embeddings & approximate nearest-neighbor search | 13 |
| 13 | LLM Question Answering | Fine-tuning a retriever–reader pipeline | 14 |
| 14 | Foundation Models & Hybrid Search | RAG, multimodal search & hybrid retrieval | 15 |

Numbering, titles, and pace are provisional — this list will evolve alongside the RecSys Series.

</details>

---

## Companion Resources

| Resource | What it is |
|---|---|
| 📰 [RecSys Series](https://gradientascent101.substack.com/t/recsys-series) | The blog series this repo accompanies |
| ✍️ [Gradient Ascent 101](https://gradientascent101.substack.com/) | The full newsletter — ML, GenAI & RecSys |
| 📕 [*AI-Powered Search*](https://www.manning.com/books/ai-powered-search) | The book this project is built on, by Trey Grainger, Doug Turnbull & Max Irwin (Manning Publications) |
| 💻 [Official book code](https://github.com/treygrainger/ai-powered-search) | The authors' own reference implementation |

---

## Contributing

Contributions, corrections, and ideas are welcome and genuinely appreciated:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-idea`
3. Commit your changes: `git commit -m "Add: your change"`
4. Push the branch and open a Pull Request

Spotted a bug, a confusing explanation, or a broken cell? Please [open an issue](../../issues) — this repo is meant to keep getting better for every learner who lands here.

---


## Acknowledgments

- **Trey Grainger, Doug Turnbull & Max Irwin** — for [*AI-Powered Search*](https://www.manning.com/books/ai-powered-search) (Manning Publications), the foundation this series builds on
- **Manning Publications** — for publishing the book that inspired this repo
- **Readers of the RecSys Series** — questions and feedback shape what gets built next

---

## Support This Project

If this repository helped something click, consider:

- **Starring** the repo so more learners can find it
- **Subscribing** to the [RecSys Series](https://gradientascent101.substack.com/t/recsys-series) so new notebooks land in your inbox
- **Opening an issue or PR** to help the next person who lands here
