import json
import os

FILE = "data/data.json"

def load_data():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return {
        "listings": {},
        "requests": {},
        "linked_list": [],
        "queue": []
    }

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)