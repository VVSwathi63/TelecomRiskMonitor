from pymongo import MongoClient
from datetime import datetime   

client = MongoClient("mongodb://localhost:27017/")

# Create / Use database
db = client["telecom_risk_monitor"]

# Create / Use collection
towers_collection = db["towers"]

def add_log_to_tower(tower_id, location, generated_log):

    new_log = {
        "timestamp": datetime.now(),
        "log_text": generated_log
    }

    towers_collection.update_one(
        {"tower_id": tower_id},
        {
            "$setOnInsert": {
                "tower_id": tower_id,
                "location": location
            },
            "$push": {
                "logs": new_log
            }
        },
        upsert=True
    )