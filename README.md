# RailSaathi AI - Ticket Confirmation Predictor

An AI-powered railway ticket confirmation predictor built with FastAPI, Scikit-learn (RandomForest), and a LangGraph multi-agent workflow.

## Key Features
- ML Confirmation Predictor: Uses a trained RandomForest model (ml/confirm_model.pkl) to predict waiting list confirmation probability based on WL number, days left, and travel class.
- LangGraph Multi-Agent Workflow: Evaluates train options and recommends backup trains or Tatkal strategies when confirmation probability is low.
- Dynamic Route Search: Supports multiple routes like Delhi-Mumbai, Delhi-Bihar, and other express routes.
- Web Dashboard: Clean frontend served directly via FastAPI.

## Tech Stack
- Backend: Python, FastAPI, Uvicorn, Pydantic
- AI / ML: Scikit-learn, Pandas, Joblib, LangGraph
- Frontend: HTML, CSS, JavaScript

## Project Structure (inside Desktop/railsaathi-agent/)
- app.py: FastAPI server and API endpoints
- index.html: Frontend web interface
- agents/graph.py: LangGraph multi-agent workflow
- agents/tools.py: Train search, ML predictor, and backup option tools
- ml/confirm_model.pkl: Trained RandomForest model

## How to Run Locally
1. git clone https://github.com/Viik16/railsaathi-ai.git
2. cd railsaathi-ai/Desktop/railsaathi-agent
3. pip install fastapi uvicorn scikit-learn pandas joblib langgraph
4. uvicorn app:app --reload
5. Open http://127.0.0.1:8000 in your browser.
