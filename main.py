from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

# In-memory DB
db = []

# Model
class Interaction(BaseModel):
    doctor_name: str
    notes: str

# Fake AI Summary
def ai_summary(text):
    return "Summary: " + text[:60]

# 1. Log Interaction
@app.post("/log")
def log_interaction(interaction: Interaction):
    summary = ai_summary(interaction.notes)
    data = {
        "id": len(db) + 1,
        "doctor_name": interaction.doctor_name,
        "notes": interaction.notes,
        "summary": summary
    }
    db.append(data)
    return {"message": "Logged", "data": data}

# 2. Get All Interactions
@app.get("/interactions")
def get_interactions():
    return db

# 3. Edit Interaction
@app.put("/edit/{id}")
def edit_interaction(id: int, interaction: Interaction):
    for item in db:
        if item["id"] == id:
            item["doctor_name"] = interaction.doctor_name
            item["notes"] = interaction.notes
            item["summary"] = ai_summary(interaction.notes)
            return {"message": "Updated", "data": item}
    return {"error": "Not found"}

# 4. Chat (Simulated AI)
@app.post("/chat")
def chat(input: dict):
    user_msg = input.get("message", "")
    return {
        "response": f"AI understood: {user_msg}",
        "summary": ai_summary(user_msg)
    }