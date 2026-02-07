import json
import math
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

# Inicialización de la API
app = FastAPI(title="API de Similitud de Perfiles - Prueba Técnica")

DB_FILE = "users.json"

# MODELO DE DATOS  

class Skills(BaseModel):
    # Validamos que los números estén entre 0 y 100 y que sean campos obligatorios
    dev_skill: int = Field(..., ge=0, le=100)
    db_skill: int = Field(..., ge=0, le=100)
    infra_skill: int = Field(..., ge=0, le=100)

class User(BaseModel):
    nombre: str
    email: str
    skills: Skills

# LOGICA DE ALMACENAMIENTO

def load_users():
    """Carga los usuarios desde el archivo JSON local."""
    if not os.path.exists(DB_FILE):
        return []
    try:
        with open(DB_FILE, "r", encoding='utf-8') as f:
            content = f.read()
            return json.loads(content) if content else []
    except Exception:
        return []

def save_user(user_data):
    """Guarda la lista actualizada de usuarios en el archivo JSON."""
    users = load_users()
    users.append(user_data)
    with open(DB_FILE, "w", encoding='utf-8') as f:
        json.dump(users, f, indent=4, ensure_ascii=False)

# ENDPOINTS 

@app.post("/user")
async def register_user(user: User):
    """Endpoint para registrar un nuevo usuario."""
    try:
        user_dict = user.model_dump()
        save_user(user_dict)
        return {"message": "Usuario registrado con éxito"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")

@app.post("/match")
async def get_match(target: Skills):
    """Busca al usuario más similar basándose en la Distancia Euclidiana."""
    users = load_users()
    
    if not users:
        raise HTTPException(status_code=404, detail="No hay usuarios registrados")

    best_match = None
    min_distance = float('inf')

    for user in users:
        u_skills = user['skills']
        
        # Fórmula: d = sqrt((x2-x1)^2 + (y2-y1)^2 + (z2-z1)^2)
        distance = math.sqrt(
            (u_skills['dev_skill'] - target.dev_skill)**2 +
            (u_skills['db_skill'] - target.db_skill)**2 +
            (u_skills['infra_skill'] - target.infra_skill)**2
        )
        
        if distance < min_distance:
            min_distance = distance
            best_match = user

    return {
        "usuario_mas_similar": best_match,
        "distancia_calculada": round(min_distance, 2)
    }