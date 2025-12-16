from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pymongo import MongoClient
from bson import ObjectId
import os

app = FastAPI()

# === MongoDB connection ===
mongo_url = os.environ.get("MONGO_URL", "mongodb://mongo:27017")
client = MongoClient(mongo_url)
db = client["vision_dashboard"]
collection = db["employees"]

# === Static files + templates ===
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# === Dashboard Route ===
@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    employees = list(collection.find())
    total = collection.count_documents({})
    states = sorted([s for s in collection.distinct("state") if s])
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "employees": employees, "total": total, "states": states}
    )

# === Add new employee ===
@app.post("/add")
async def add_employee(
    name: str = Form(...),
    age: int = Form(...),
    state: str = Form(...),
    city: str = Form(...),
    job: str = Form(...),
    salary: float = Form(...)
):
    emp = {"name": name, "age": age, "state": state, "city": city, "job": job, "salary": salary}
    collection.insert_one(emp)
    return JSONResponse({"message": "Employee added successfully"})

# === Filter employees by state ===
@app.get("/filter_by_state/{state}")
async def filter_by_state(state: str):
    employees = list(collection.find({"state": state}, {"name": 1, "age": 1}))
    for emp in employees:
        emp["_id"] = str(emp["_id"])
    return employees

# === Get employee by ObjectID ===
@app.get("/employee/{emp_id}")
async def get_employee(emp_id: str):
    try:
        emp = collection.find_one({"_id": ObjectId(emp_id)})
    except Exception:
        return JSONResponse({"error": "Invalid id"}, status_code=400)
    if not emp:
        return JSONResponse({"error": "Employee not found"}, status_code=404)
    emp["_id"] = str(emp["_id"])
    return emp

# === Delete employee ===
@app.post("/delete/{emp_id}")
async def delete_employee(emp_id: str):
    collection.delete_one({"_id": ObjectId(emp_id)})
    return JSONResponse({"message": "Employee deleted successfully"})

# === Edit employee ===
@app.post("/edit/{emp_id}")
async def edit_employee(
    emp_id: str,
    name: str = Form(...),
    age: int = Form(...),
    state: str = Form(...),
    city: str = Form(...),
    job: str = Form(...),
    salary: float = Form(...)
):
    collection.update_one(
        {"_id": ObjectId(emp_id)},
        {"$set": {"name": name, "age": age, "state": state, "city": city, "job": job, "salary": salary}}
    )
    return JSONResponse({"message": "Employee updated successfully"})
