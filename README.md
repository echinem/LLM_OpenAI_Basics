# LLM OpenAI Basics

A collection of beginner-friendly Python scripts demonstrating foundational OpenAI API concepts using the latest `OpenAI` client interface.

---

## 📂 Project Overview

| File | Description |
| :--- | :--- |
| [`llm_basics.py`](./llm_basics.py) | Covers basic API requests, multi-turn chat conversations, system instructions, temperature/max_tokens tuning, and streaming responses. |
| [`structured_output.py`](./structured_output.py) | Demonstrates how to parse type-safe, structured JSON responses using **Pydantic** models (`client.responses.parse`). |
| [`tool_calls.py`](./tool_calls.py) | Demonstrates function calling / tool use by defining a weather lookup tool, extracting model tool calls, executing local code, and sending results back. |

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10+
- An OpenAI API key

### 2. Clone the Repository
```bash
git clone https://github.com/echinem/LLM_OpenAI_Basics.git
cd LLM_OpenAI_Basics
```

### 3. Set Up Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# On macOS/Linux:
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install openai python-dotenv pydantic
```

### 5. Configure Environment Variables
Create a `.env` file in the root directory:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

---

## 🏃 Running the Scripts

Run any of the examples:

```bash
# Basic interactions, multi-turn chat, and streaming
python llm_basics.py

# Structured outputs with Pydantic
python structured_output.py

# Function calling / Tool use
python tool_calls.py
```
