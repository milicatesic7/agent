# First AI Agent

A local AI agent built with **Python**, **smolagents**, **Ollama**, and **Gradio**.

This project explores the development of AI agents capable of using tools, executing Python code, and interacting with users through a web-based interface.

## Features

- Local LLM inference using Ollama
- Code execution through Hugging Face smolagents
- Interactive Gradio chat interface
- Custom Python tools
- Current time lookup across time zones
- Web search using DuckDuckGo
- Image generation tool integration

## Tech Stack

- Python
- Hugging Face smolagents
- Ollama
- Qwen 2.5 Coder 3B
- LiteLLM
- Gradio
- DuckDuckGo Search

## Getting Started

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd First_agent_template
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
source .venv/Scripts/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and run Ollama

Download Ollama and pull the model:

```bash
ollama pull qwen2.5-coder:3b
```

Make sure Ollama is running locally.

### 5. Run the application

```bash
python app.py
```

Open the local Gradio URL displayed in the terminal.

## Project Goal

The goal of this project is to explore how LLMs can be combined with tools and code execution to create useful AI agents that can perform tasks beyond ordinary text generation.

## Future Improvements

- Add more custom tools
- Improve agent reasoning and reliability
- Add conversation memory
- Experiment with different local models
