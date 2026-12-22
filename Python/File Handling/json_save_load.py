# Saving and loading a dictionary using a JSON file
import json

user = {"name": "Shayan", "age": 22, "skills": ["Python", "SQL"]}

with open("user.json", "w") as f:
    json.dump(user, f, indent=2)
print("Saved user.json")

with open("user.json", "r") as f:
    loaded = json.load(f)

print("Loaded name:", loaded["name"])
print("Skills:", ", ".join(loaded["skills"]))