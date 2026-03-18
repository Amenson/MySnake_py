import json

tasks = ["Acheter du pain", "Appeler maman"]

# Sérialiser et écrire dans un fichier
with open("tasks.json", "w", encoding="utf-8") as f:
  json.dump(tasks, f, ensure_ascii=False, indent=2)

# Lire et désérialiser
with open("tasks.json", "r", encoding="utf-8") as f:
  tasks_loaded = json.load(f)