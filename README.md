## AI Platform Bootcamp

## Project Purpose

This project is part of my transition into a systems-oriented engineering role focused on building reliable, scalable platforms.

My goal is to develop the ability to design and operate systems that support multiple use cases, with strong reliability, clear structure, and the ability to scale and evolve over time.

---

## What I’m Learning

- Building reliable system integrations using APIs
- Designing systems with clear structure and separation of concerns
- Debugging and troubleshooting failures quickly and effectively
- Managing configuration and secrets in a secure and scalable way
- Creating reproducible environments for consistent system behavior

## High-Level Architecture (Day 0)

Developer Machine
↓
Python Runtime (venv)
↓
Application Script (day0_test.py)
↓
Configuration Layer (.env → environment variables)
↓
OpenAI Client SDK
↓
External API (OpenAI)
↓
Response Object
↓
Output Extraction (response.output_text)
↓
Terminal Output

## How to Run

git clone <repo-url>
cd ai-platform-bootcamp

python-m venv .venv
source .venv/bin/activate

pip install openai httpx python-dotenv rich tenacity

cp .env.example .env

# add your OPENAI_API_KEY to .env

python src/day0_test.py

## Project Structure


ai-platform-bootcamp/
├── src/
│   └── day0_test.py
├── .env.example
├── .gitignore
└── README.md

## Day 0 Setup

- Python 3.12 environment configured
- Virtual environment (.venv) created and activated
- Dependencies installed (openai, httpx, python-dotenv, rich, tenacity)
- API key securely stored using `.env`
- Minimal API call successfully executed
- Git repository initialized with `.gitignore` configured

## Day 0 Insights

- Reliable systems start with a clean and reproducible setup
- Configuration should be validated early to prevent cascading failures
- API calls are distributed system operations and can fail at the configuration, authentication, network, or provider level
- Separating environment, code, and dependencies improves predictability
- Building structure early leads to more scalable and maintainable systems

## Troubleshooting

- Ensure `.env` exists and contains `OPENAI_API_KEY`
- Activate virtual environment before running the script
- Install dependencies if modules are missing
- Verify API key is valid if authentication fails


