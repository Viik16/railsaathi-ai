# RailSaathi AI - Ticket Confirmation Predictor & Agent

An AI-powered railway ticket confirmation predictor built with **FastAPI**, **Scikit-learn (RandomForest)**, and a **LangGraph** multi-agent workflow.

## Features
- **ML Confirmation Predictor:** Uses a trained RandomForest model (`confirm_model.pkl`) to predict waiting list confirmation probability.
- **LangGraph Agentic Workflow:** Conditional routing to evaluate train chances and suggest backup/alternative options when probability is low.
- **Dynamic Route Search:** Supports multiple routes (Delhi–Mumbai, Delhi–Bihar, and generic express routes).
- **Web Dashboard:** Clean frontend served directly via FastAPI.

## Tech Stack
- Python, FastAPI, Uvicorn, Pydantic
- Scikit-learn, Pandas, Joblib, LangGraph
- HTML, CSS, JavaScript

## How to Run Locally
1. Create and activate virtual environment (`venv`)
2. Install packages: `pip install fastapi uvicorn scikit-learn pandas joblib langgraph`
3. Run the server: `uvicorn app:app --reload`
4. Open `http://127.0.0.1:8000` in your browser.