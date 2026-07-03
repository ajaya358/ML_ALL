# ML → AI → Generative AI → Agentic AI — Learning Roadmap

> **How to use this file:** Complete one phase at a time. Check off each step when done.  
> Your hands-on project lives in `ml_training_project/` — reuse it throughout.

---

## Overview

```
Phase 1: ML Foundations        (Weeks 1–4)
        ↓
Phase 2: Deep Learning & AI    (Weeks 5–10)
        ↓
Phase 3: Generative AI         (Weeks 11–14)
        ↓
Phase 4: Agentic AI            (Weeks 15–18)
```

**Daily habit:** 1–2 hours coding > 3 hours watching videos.

---

## Phase 0 — Setup (Do This First)

- [ ] Install Python 3.10+ ([python.org](https://www.python.org/downloads/))
- [ ] Open terminal in `ml_training_project/`
- [ ] Run: `pip install -r requirements.txt`
- [ ] Run the full pipeline:
  ```bash
  python 01_data_cleaning.py
  python 02_train_model.py
  python 03_make_prediction.py
  ```
- [ ] Confirm `models/customer_prediction_model.pkl` is created
- [ ] Read `ml_training_project/README.md` once

**You are done with Phase 0 when all three scripts run without errors.**

---

## Phase 1 — Machine Learning Foundations (Weeks 1–4)

**Goal:** Understand data → train model → evaluate → predict.

### Week 1 — Python & Data

- [ ] Learn Python basics: variables, loops, functions, lists, dicts
- [ ] Learn pandas: `read_csv`, `head`, `info`, `dropna`, `drop_duplicates`
- [ ] Open `data/raw/csv_data/customer_data.csv` and explore it manually
- [ ] Read `01_data_cleaning.py` line by line — understand every step
- [ ] Create folder `notebooks/` and make your first Jupyter notebook
- [ ] Plot one column with matplotlib (e.g. age distribution)

**Resources:**
- [pandas Getting Started](https://pandas.pydata.org/docs/getting_started/index.html)
- Kaggle Learn: Python, Pandas (free, short)

### Week 2 — Supervised Learning

- [ ] Understand: features (X) vs target (y)
- [ ] Understand: train/test split (why 80/20?)
- [ ] Read `02_train_model.py` — follow the full flow
- [ ] Learn what Random Forest does (high level: many trees vote)
- [ ] Change `test_size` from 0.2 to 0.3 — note accuracy change
- [ ] Try `LogisticRegression` instead of `RandomForestClassifier`
- [ ] Compare which model performs better on your data

**Key concepts to write in your own notes:**
- Classification vs regression
- Overfitting vs underfitting
- Accuracy, precision, recall

### Week 3 — Evaluation & Improvement

- [ ] Read the `classification_report` output from training
- [ ] Learn confusion matrix — plot one with sklearn
- [ ] Try adding/removing a feature — see impact on accuracy
- [ ] Handle categorical data (gender encoding in the script)
- [ ] Clean `sales_data.csv` and build a **second model** (e.g. predict something from sales)

**Mini project (end of Week 3):**
- [ ] Pick any CSV from Kaggle (titanic, iris, housing)
- [ ] Clean → train → evaluate → save model
- [ ] Write 5 sentences: what worked, what didn't

### Week 4 — ML Workflow Mastery

- [ ] Understand the full pipeline: raw → processed → model → predict
- [ ] Read `03_make_prediction.py` — test with your own customer rows
- [ ] Learn `joblib` save/load — why we persist models
- [ ] Add a `if __name__ == "__main__"` guard to scripts (good practice)
- [ ] Document your project in a short `MY_NOTES.md` (optional)

**Phase 1 complete when:** You can train a classifier on any CSV without copying blindly.

---

## Phase 2 — Deep Learning & AI (Weeks 5–10)

**Goal:** Neural networks, images, text — the bridge to modern AI.

### Week 5–6 — Neural Network Basics

- [ ] Watch 3Blue1Brown: Neural Networks series (intuition, not math-heavy)
- [ ] Learn: neuron, layer, activation, loss, gradient descent
- [ ] Run a Keras/TensorFlow MNIST example (handwritten digits)
- [ ] Train until >95% accuracy on MNIST
- [ ] Understand epochs, batch size, learning rate

**Resources:**
- [TensorFlow Beginner Tutorial](https://www.tensorflow.org/tutorials)
- Fast.ai Practical Deep Learning (free)

### Week 7 — Computer Vision

- [ ] Download a small cats vs dogs dataset (Kaggle)
- [ ] Put images in `data/raw/images/cats/` and `data/raw/images/dogs/`
- [ ] Build a CNN classifier (Keras `Sequential` or transfer learning)
- [ ] Use a pretrained model (MobileNetV2 or ResNet) — fine-tune on cats/dogs
- [ ] Save model to `models/` like your sklearn pipeline

### Week 8 — NLP Basics

- [ ] Learn: tokenization, embeddings (word → vector)
- [ ] Build a simple text classifier (spam vs not spam, or sentiment)
- [ ] Use `TfidfVectorizer` + sklearn first (classic ML on text)
- [ ] Then try a small transformer via Hugging Face (`pipeline`)

### Week 9–10 — Consolidation

- [ ] Complete one end-to-end deep learning project of your choice:
  - Image: fruit classifier, face mask detector
  - Text: review sentiment, news category
  - Tabular: neural net vs Random Forest on same CSV — compare
- [ ] Write a README for your new project
- [ ] Deploy nothing yet — focus on training and evaluation

**Phase 2 complete when:** You have trained at least one CNN and one text model.

---

## Phase 3 — Generative AI (Weeks 11–14)

**Goal:** Use LLMs and image generators — build real applications.

### Week 11 — LLM APIs

- [ ] Sign up for an LLM API (OpenAI, Anthropic, Google, or run **Ollama** locally free)
- [ ] Write a Python script: send a prompt → print response
- [ ] Learn: system prompt, user prompt, temperature, max tokens
- [ ] Build: summarizer (paste long text → get summary)
- [ ] Build: JSON extractor (unstructured text → structured JSON)

### Week 12 — Prompt Engineering

- [ ] Practice few-shot prompting (give 2–3 examples in the prompt)
- [ ] Practice chain-of-thought ("think step by step")
- [ ] Build a simple chatbot CLI that remembers last 5 messages
- [ ] Handle API errors and rate limits in your code

### Week 13 — RAG (Retrieval-Augmented Generation)

- [ ] Learn: embed text → store in vector DB → retrieve relevant chunks → answer
- [ ] Use your project data: `products.json`, `customer_data.csv`, README files
- [ ] Tools: `chromadb` or `faiss` + `sentence-transformers` + any LLM
- [ ] Build: "Ask questions about my product catalog" bot
- [ ] Test: ask questions whose answers are only in your files

### Week 14 — Image & Code Generation (Optional but valuable)

- [ ] Try image generation API (DALL·E, Stable Diffusion via API or local)
- [ ] Use LLM to generate Python code → run it safely → fix errors in a loop
- [ ] **Capstone:** RAG chatbot over `ml_training_project` docs + data

**Phase 3 complete when:** You have a working RAG app over your own data.

---

## Phase 4 — Agentic AI (Weeks 15–18)

**Goal:** AI that plans, uses tools, and completes multi-step tasks.

### Week 15 — Tools & Function Calling

- [ ] Learn: agent = LLM + tools + loop
- [ ] Define Python functions: `read_file`, `run_prediction`, `search_csv`
- [ ] Connect functions to LLM via function calling (OpenAI tools / similar)
- [ ] Build: agent that answers "Will customer X buy again?" by calling your ML model

### Week 16 — ReAct Pattern

- [ ] Learn ReAct: Reason → Act → Observe → repeat
- [ ] Build a simple agent loop in plain Python (no framework first)
- [ ] Give agent 3 tools: read file, run script, query model
- [ ] Task example: "Clean latest CSV and retrain the model"

### Week 17 — Agent Frameworks

- [ ] Pick one framework and complete its quickstart:
  - [LangGraph](https://langchain-ai.github.io/langgraph/) (recommended)
  - LangChain Agents
  - CrewAI (multi-agent)
- [ ] Rebuild your Week 16 agent using the framework
- [ ] Add memory: remember user preferences across turns

### Week 18 — Final Capstone Agent

- [ ] Build **ML Assistant Agent** for your project:
  1. Reads raw data from `data/raw/`
  2. Runs cleaning if needed
  3. Trains or loads model
  4. Makes predictions on user-provided values
  5. Explains results in plain English
- [ ] Optional: simple Gradio or Streamlit UI
- [ ] Write `CAPSTONE.md`: architecture diagram + what you learned

**Phase 4 complete when:** Your agent completes a 3+ step task without you running scripts manually.

---

## Quick Reference — Concepts by Phase

| Phase | Core skills | Tools |
|-------|-------------|-------|
| 1 ML | pandas, sklearn, train/test, metrics | Jupyter, matplotlib |
| 2 AI/DL | CNN, NLP, transfer learning | TensorFlow/Keras, Hugging Face |
| 3 Gen AI | prompts, RAG, embeddings | LLM APIs, ChromaDB, Ollama |
| 4 Agentic | tools, planning, memory | LangGraph, function calling |

---

## Project Ideas (Pick One Per Phase)

1. **ML:** Customer churn predictor (extend current project)
2. **DL:** Cats vs dogs or sentiment analyzer
3. **Gen AI:** Product Q&A bot over your JSON/CSV data
4. **Agent:** Auto-ML agent that cleans, trains, and predicts on command

---

## Free Resources (Curated)

| Topic | Resource |
|-------|----------|
| ML | [scikit-learn tutorials](https://scikit-learn.org/stable/tutorial/index.html) |
| ML practice | [Kaggle Learn](https://www.kaggle.com/learn) |
| Deep Learning | [Fast.ai](https://course.fast.ai/) |
| Neural net intuition | 3Blue1Brown on YouTube |
| LLMs | [Anthropic Prompt Engineering](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) |
| RAG | LangChain RAG docs |
| Agents | [LangGraph docs](https://langchain-ai.github.io/langgraph/) |
| Local LLMs | [Ollama](https://ollama.com/) |

---

## Progress Tracker

| Phase | Status | Started | Completed |
|-------|--------|---------|-----------|
| 0 Setup | ⬜ Not started | | |
| 1 ML Foundations | ⬜ Not started | | |
| 2 Deep Learning | ⬜ Not started | | |
| 3 Generative AI | ⬜ Not started | | |
| 4 Agentic AI | ⬜ Not started | | |

Update this table as you go. Change ⬜ → 🔄 in progress → ✅ done.

---

## When You're Ready to Start

**Step 1:** Open this file.  
**Step 2:** Begin **Phase 0 — Setup**.  
**Step 3:** When Phase 0 is checked off, message: *"Start Phase 1"* and we'll go step by step together.

Good luck. Build something every week.
