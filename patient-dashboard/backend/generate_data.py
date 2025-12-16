import random
from faker import Faker
from pymongo import MongoClient

fake = Faker()

client = MongoClient("mongodb://admin:admin123@mongo-patient:27017/")
db = client["patients_db"]
patients = db["patients"]

states = ["Maharashtra", "Himachal Pradesh", "Karnataka", "Delhi", "Punjab"]
diseases = ["Flu", "Covid-19", "Malaria", "Dengue", "Typhoid"]
hospitals = {
    "Maharashtra": ["Apollo Pune", "Fortis Mumbai"],
    "Himachal Pradesh": ["Indira Hospital Shimla", "HP Medical Dharamshala"],
    "Karnataka": ["Narayana Bangalore", "Fortis Bangalore"],
    "Delhi": ["AIIMS Delhi", "Max Delhi"],
    "Punjab": ["PGI Chandigarh", "Fortis Amritsar"]
}

patients.delete_many({})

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
