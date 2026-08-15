# MCP Agent Project

A wrapper and CLI tool using `langchain-mcp-adapters`, `langgraph`, `langchain-ollama`, and Bright Data MCP tools to query real-time search data.

## Setup Instructions

1. **Install Prerequisites**: Ensure Python 3.10+ and Node.js (`npx`) are installed.
2. **Create Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Environment Variables**:
   Copy `.env.example` to `.env` and fill in your `BRIGHT_DATA_API_TOKEN`:
   ```bash
   cp .env.example .env
   ```

## Usage

### Direct Command Line Query
```bash
python main.py "what's the current weather in Bangalore? share me with date and time also as well"
```

### Interactive Mode
```bash
python main.py
```

### Specify Custom Ollama Model
```bash
python main.py "latest tech news" --model qwen2.5:3b
```

## Running Tests
```bash
pytest tests/
```
