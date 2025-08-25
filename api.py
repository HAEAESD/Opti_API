from fastapi import FastAPI
from pydantic import BaseModel
import uuid

app = FastAPI()

API_PASSWORD = "FcMMM2684"  # Mot de passe admin pour générer les clés

class AdminRequest(BaseModel):
    admin_password: str

@app.get("/")
def root():
    return {"message": "✅ API PCBooster est en ligne !"}

@app.post("/generate_key")
def generate_key(request: AdminRequest):
    if request.admin_password != API_PASSWORD:
        return {"error": "Mot de passe incorrect ❌"}
    key = str(uuid.uuid4())
    return {"key": key}
