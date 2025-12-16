from flask import Flask, jsonify, request
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)

client = MongoClient("mongodb://admin:admin123@mongo-patient:27017/")
db = client["patients_db"]
patients = db["patients"]

# Get all states
@app.route("/states")
def get_states():
    return jsonify(patients.distinct("state"))

# Get hospitals for a state
@app.route("/hospitals")
def get_hospitals():
    state = request.args.get("state")
    if not state:
        return jsonify([])
    return jsonify(patients.distinct("hospital", {"state": state}))

# Get diseases for a state + hospital
@app.route("/diseases")
def get_diseases():
    state = request.args.get("state")
    hospital = request.args.get("hospital")
    query = {}
    if state: query["state"] = state
    if hospital: query["hospital"] = hospital
    return jsonify(patients.distinct("disease", query))

# Get filtered patients
@app.route("/patients")
def get_patients():
    state = request.args.get("state")
    hospital = request.args.get("hospital")
    disease = request.args.get("disease")
    query = {}
    if state: query["state"] = state
    if hospital: query["hospital"] = hospital
    if disease: query["disease"] = disease

    data = list(patients.find(query))
    for d in data:
        d["_id"] = str(d["_id"])
    return jsonify(data)

# Add a new patient
@app.route("/add_patient", methods=["POST"])
def add_patient():
    data = request.json
    total_bill = int(data.get("total_bill", 0))
    paid_bill = int(data.get("paid_bill", 0))
    data["pending_bill"] = total_bill - paid_bill
    patients.insert_one(data)
    return jsonify({"status": "success"}), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
