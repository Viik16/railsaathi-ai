from typing import TypedDict, List, Dict
from langgraph.graph import StateGraph, END
from agents.tools import search_trains, predict_confirmation_chance, find_alternatives

# 1. Shared State (Jo data ek step se dusre step tak jayega)
class AgentState(TypedDict):
    source: str
    destination: str
    trains: List[Dict]
    best_chance: float
    alternatives: List[Dict]
    final_message: str

# 2. Node 1: Trains Search Karna
def search_node(state: AgentState):
    trains = search_trains(state["source"], state["destination"])
    return {"trains": trains}

# 3. Node 2: Har train ka Confirmation Chance % nikalna
def predictor_node(state: AgentState):
    updated_trains = []
    best_chance = 0.0
    
    for t in state["trains"]:
        pred = predict_confirmation_chance(
            wl_number=t["wl_number"],
            days_left=t["days_left"],
            travel_class=t["travel_class"],
            is_festival=t["is_festival"]
        )
        t["confirmation_chance"] = pred["confirmation_chance_percent"]
        t["status"] = pred["status"]
        updated_trains.append(t)
        
        if t["confirmation_chance"] > best_chance:
            best_chance = t["confirmation_chance"]
            
    return {"trains": updated_trains, "best_chance": best_chance}

# 4. Conditional Router (Agent ka Dimaag)
def check_confirmation_router(state: AgentState):
    if state["best_chance"] >= 60:
        return "safe_booking"
    else:
        return "find_alternatives"

# 5. Node 3A: Agar Chance >= 60% hai
def safe_booking_node(state: AgentState):
    return {
        "alternatives": [],
        "final_message": f"Good news! Best confirmation chance {state['best_chance']}% hai. Aap safely book kar sakte hain."
    }

# 6. Node 3B: Agar Chance < 60% hai
def alternative_node(state: AgentState):
    alts = find_alternatives(state["source"], state["destination"])
    return {
        "alternatives": alts,
        "final_message": f"Alert! Confirmation chance sirf {state['best_chance']}% hai (risky). Ye backup options try karein:"
    }

# 7. Graph (Workflow) ko jodna
workflow = StateGraph(AgentState)

workflow.add_node("search", search_node)
workflow.add_node("predict", predictor_node)
workflow.add_node("safe_booking", safe_booking_node)
workflow.add_node("alternative_advisor", alternative_node)

workflow.set_entry_point("search")
workflow.add_edge("search", "predict")

workflow.add_conditional_edges(
    "predict",
    check_confirmation_router,
    {
        "safe_booking": "safe_booking",
        "find_alternatives": "alternative_advisor"
    }
)

workflow.add_edge("safe_booking", END)
workflow.add_edge("alternative_advisor", END)

railsaathi_agent = workflow.compile()