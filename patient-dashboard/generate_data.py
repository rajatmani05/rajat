# backend/generate_data.py

import random
from faker import Faker
from pymongo import MongoClient

fake = Faker()

# Connect to MongoDB inside Docker
client = MongoClient("mongodb://admin:admin123@mongo-patient:27017/")
db = client["patients_db"]
patients = db["patients"]

# Example data
states = ["Maharashtra", "Himachal Pradesh", "Karnataka", "Delhi", "Punjab"]
diseases = ["Flu", "Covid-19", "Malaria", "Dengue", "Typhoid"]
hospitals = {
    "Maharashtra": ["Apollo Pune", "Fortis Mumbai"],
    "Himachal Pradesh": ["Indira Hospital Shimla", "HP Medical Dharamshala"],
    "Karnataka": ["Narayana Bangalore", "Fortis Bangalore"],
    "Delhi": ["AIIMS Delhi", "Max Delhi"],
    "Punjab": ["PGI Chandigarh", "Fortis Amritsar"]
}

# Clear existing data
patients.delete_many({})

# Generate 200 random patients
for _ in range(200):
    state = random.choice(states)
    patient = {
        "name": fake.name(),
        "age": random.randint(1, 90),
        "mobile": fake.phone_number(),
        "state": state,
        "address": fake.city(),
        "disease": random.choice(diseases),
        "hospital": random.choice(hospitals[state]),
        "total_bill": random.randint(80000, 200000),
        "paid_bill": random.randint(40000, 120000)
    }
    patient["pending_bill"] = patient["total_bill"] - patient["paid_bill"]
    patients.insert_one(patient)

print("✅ Inserted 200 random patients successfully!")
