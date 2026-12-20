import joblib
import pandas as pd

# Hamara banaya hua ML model load karna
model = joblib.load("ml/confirm_model.pkl")

def search_trains(source: str, destination: str):
    """Source aur destination ke hisaab se trains aur unka WL status lata hai."""
    src = source.strip().lower()
    dst = destination.strip().lower()

    # Delhi <-> Mumbai route
    if ("delhi" in src and "mumbai" in dst) or ("mumbai" in src and "delhi" in dst):
        return [
            {
                "train_no": "12952",
                "name": "Mumbai Tejas Rajdhani Exp",
                "source": source,
                "destination": destination,
                "wl_number": 18,
                "days_left": 12,
                "travel_class": 1,
                "is_festival": 0,
            },
            {
                "train_no": "12954",
                "name": "August Kranti Rajdhani Exp",
                "source": source,
                "destination": destination,
                "wl_number": 6,
                "days_left": 15,
                "travel_class": 1,
                "is_festival": 0,
            },
        ]

    # Delhi <-> Bihar (Motihari / Patna / Muzaffarpur) route
    elif ("delhi" in src and any(c in dst for c in ["motihari", "patna", "muzaffarpur"])) or \
         (any(c in src for c in ["motihari", "patna", "muzaffarpur"]) and "delhi" in dst):
        return [
            {
                "train_no": "12211",
                "name": "Garib Rath Express",
                "source": source,
                "destination": destination,
                "wl_number": 45,
                "days_left": 10,
                "travel_class": 1,
                "is_festival": 0,
            },
            {
                "train_no": "14010",
                "name": "Champaran Satyagrah Exp",
                "source": source,
                "destination": destination,
                "wl_number": 8,
                "days_left": 20,
                "travel_class": 0,
                "is_festival": 0,
            },
        ]

    # Baaki kisi bhi route ke liye
    else:
        return [
            {
                "train_no": "12002",
                "name": f"{source.title()} - {destination.title()} Superfast Exp",
                "source": source,
                "destination": destination,
                "wl_number": 14,
                "days_left": 14,
                "travel_class": 1,
                "is_festival": 0,
            },
            {
                "train_no": "12618",
                "name": f"{source.title()} - {destination.title()} Mail Express",
                "source": source,
                "destination": destination,
                "wl_number": 32,
                "days_left": 7,
                "travel_class": 0,
                "is_festival": 0,
            },
        ]

def predict_confirmation_chance(wl_number: int, days_left: int, travel_class: int, is_festival: int = 0):
    """ML model se waiting list ticket ka exact confirmation chance % nikalta hai."""
    input_data = pd.DataFrame([{
        "wl_number": wl_number,
        "days_left": days_left,
        "travel_class": travel_class,
        "is_festival": is_festival,
    }])
    
    # Probability nikalna (0 se 100%)
    chance = model.predict_proba(input_data)[0][1] * 100
    chance = round(chance, 2)
    
    if chance >= 75:
        status = "High Chance (Safe to Book)"
    elif chance >= 50:
        status = "Medium Chance (Risky)"
    else:
        status = "Low Chance (Try Alternative)"
        
    return {
        "confirmation_chance_percent": chance,
        "status": status
    }

def find_alternatives(source: str, destination: str):
    """Agar confirmation chance kam ho to backup trains ya Tatkal advice deta hai."""
    return [
        {"option": "Alternative Train", "name": "12566 Bihar Sampark Kranti", "status": "RAC 12 (High Chance)"},
        {"option": "Smart Strategy", "name": "Tatkal Booking", "status": "1 din pehle 10:00 AM (AC) / 11:00 AM (SL) try karein"},
    ]