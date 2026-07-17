# AI Code Reviewer

A FastAPI application that reviews Python code using an OpenAI-compatible API.

## Features
- Review uploaded Python code
- Find bugs and code smells
- Suggest improvements
- Generate docstrings
- REST API
- Ready for Docker

## Setup
```bash
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```
