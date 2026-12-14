import json
import os

JSON_FILE = "saved_data.json"

def load_data():
    if not os.path.exists(JSON_FILE):
        return {}
    with open(JSON_FILE, "r") as file:
        return json.load(file)

def save(freelancer_name, role, project_name):
    data = load_data()

    # Create a project list
    if project_name not in data:
        data[project_name] = []

    # Appending a freelancer`s dictionary
    data[project_name].append({
        "name": freelancer_name, 
        "role": role
    })

    # Writing updated data to the file
    with open(JSON_FILE, "w") as file:
        json.dump(data, file, indent=4)

    return data[project_name] #returns an array of project_name
