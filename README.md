# Genetic-AI

A basic Retrieval-Augmented Generation (RAG) and LLM exploration project in Python. It covers text chunking, generating vector embeddings, computing cosine similarity for semantic retrieval, and calling both cloud (Google GenAI) and local (`Ollama`) models[cite: 1, 2, 3, 6, 8, 9, 10].

## Project Overview

This repository brings together small, focused scripts demonstrating core building blocks of a RAG workflow:

* **Text Chunking (`chunks.py`):** Splits multi-line text blocks into individual chunks for downstream processing[cite: 6].
* **Embeddings & Semantic Search (`embeddings.py`, `emb_with_num.py`, `emb_.py`):** Uses `gemini-embedding-2` to convert text and user questions into vector embeddings and ranks documents against a query using cosine similarity[cite: 8, 9, 10].
* **LLM & Streaming Experiments (`gemini_test.py`, `stram_test.py`, `error_h.py`):** Tests Google GenAI interactions, streaming responses, and API error handling[cite: 1, 2, 4].
* **Local Model Inference (`local_model.py`):** Runs prompts locally via `ollama` (e.g., `gemma3:1b`)[cite: 3].

## Security & `.env` Policy

* **Never upload `.env` or API keys** to GitHub.
* Store secrets in a local `.env` file or environment variables (such as `GEMINI_API_KEY`), and ensure `.env` is listed in `.gitignore` before committing or pushing.
* Replace any hardcoded test keys in scripts with environment variables before sharing code publicly.

## Getting Started

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd Genetic-AI
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   # macOS / Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install google-genai numpy ollama
   ```

4. **Configure environment variables locally (do not commit `.env`)**
   Create a `.env` file in the project root:
   ```env
   GEMINI_API_KEY=your_actual_api_key_here
   ```
   Load it in your shell or script before running the GenAI examples, and make sure Ollama is running locally if you test `local_model.py`[cite: 3].