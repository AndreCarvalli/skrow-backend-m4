
import json
import os

JSON_FILE = "saved_data.json"


def load_data():
    if not os.path.exists(JSON_FILE):
        return {
            "freelancers": [],
            "projects": {}
        }

    with open(JSON_FILE, "r") as file:
        return json.load(file)


def save_data(data):
    with open(JSON_FILE, "w") as file:
        json.dump(data, file, indent=4)
