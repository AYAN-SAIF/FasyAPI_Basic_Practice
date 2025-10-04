from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal
from fastapi.responses import JSONResponse
import json

app = FastAPI()

class Patient(BaseModel):
    id: Annotated[str, Field(..., description="ID of the Patient", examples=["P001", "P002"])]
    name: Annotated[str, Field(..., description="Name of the Patient", examples=["Ayan", "Mateen"])]
    city: Annotated[str, Field(..., description="Name of the city", examples=["Karachi", "Lahore"])]
    age: Annotated[int, Field(..., gt=0, lt=100, description="Age of the Patient")]
    gender: Annotated[Literal["Male", "Female", "Others"], Field(..., description="Gender of the Patient")]
    height: Annotated[float, Field(..., description="Height of the Patient (meters)")]
    weight: Annotated[float, Field(..., description="Weight of the Patient (kg)")]

    @computed_field
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)

    @computed_field
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif self.bmi < 25:
            return "Normal"
        elif self.bmi < 30:
            return "Overweight"
        else:
            return "Obese"

def load_data():
    try:
        with open("patient.json", "r") as f:
            data = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}
    return data

def save_data(data):
    with open("patient.json", "w") as f:
        json.dump(data, f)

@app.get("/")
def hello():
    return {"message": "Patient Management System API"}

@app.post("/create")
def create_patient(patient: Patient):
    data = load_data()
    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient already exists")
    data[patient.id] = patient.model_dump(exclude=["id"])
    save_data(data)
    return JSONResponse(status_code=201, content={"message": "Patient created successfully"})
