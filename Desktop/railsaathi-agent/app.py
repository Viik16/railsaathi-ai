from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from agents.graph import railsaathi_agent

app = FastAPI(
    title="RailSaathi AI - Ticket Booking & Confirmation Predictor Agent",
    description="Multi-Agent LangGraph workflow with ML-based Confirmation Chance Predictor",
    version="1.0"
)

class TicketRequest(BaseModel):
    source: str
    destination: str

@app.get("/")
def home():
    return FileResponse("index.html")

@app.post("/check-ticket")
def check_ticket(req: TicketRequest):
    initial_state = {
        "source": req.source,
        "destination": req.destination,
        "trains": [],
        "best_chance": 0.0,
        "alternatives": [],
        "final_message": ""
    }
    result = railsaathi_agent.invoke(initial_state)
    return result