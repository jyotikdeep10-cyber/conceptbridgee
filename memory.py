import os
from pymongo import MongoClient
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(
    os.getenv("MONGO_URI"),
    tls=True,
    tlsAllowInvalidCertificates=True
)

db = client["conceptbridge"]
collection = db["student_progress"]

def save_study_session(concept, understood, weak_areas):
    session = {
        "concept": concept,
        "understood": understood,
        "weak_areas": weak_areas,
        "date": datetime.now(),
        "review_due": False
    }
    collection.insert_one(session)
    print(f"✓ Saved: {concept} studied today")

def get_my_progress():
    sessions = list(collection.find({}, {"_id": 0}))
    if not sessions:
        print("No sessions yet. Start studying!")
        return
    print("\n--- Your Study History ---")
    for s in sessions:
        print(f"Topic: {s['concept']} | Date: {s['date'].strftime('%d %b')} | Weak areas: {s['weak_areas']}")

# Test it
#save_study_session("Laplace Transform", True, ["derivation", "inverse Laplace"])
#get_my_progress()