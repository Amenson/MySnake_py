import tkinter as tk
import json
from pathlib import Path

# Fichier de données
DATA_FILE = Path("tasks.json")

# Liste en mémoire
tasks = []

def load_tasks(path: Path):
  try:
    with path.open("r", encoding="utf-8") as f:
      data = json.load(f)
    if not isinstance(data, list):
      raise ValueError("Format inattendu : attendu une liste.")
    return data
  except FileNotFoundError:
    # Pas de fichier : on démarre avec une liste vide
    return []
  except json.JSONDecodeError:
    # Fichier corrompu : on renomme pour le conserver et on repart à zéro
    corrupt = path.with_suffix(path.suffix + ".corrupt")
    try:
      path.replace(corrupt)
    except Exception:
      # Si on ne peut même pas renommer, on ignore mais on avertit via status
      status_var.set("Attention : fichier corrompu et non déplaçable.")
      return []
    status_var.set(f"Fichier corrompu renommé en {corrupt.name}. Démarrage avec liste vide.")
    return []
  except Exception as e:
    status_var.set(f"Erreur au chargement : {e}")
    return []

def save_tasks(path: Path, data):
  try:
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as f:
      json.dump(data, f, ensure_ascii=False, indent=2)
    tmp.replace(path)  # Écriture atomique dans la plupart des systèmes
    status_var.set("Sauvegarde effectuée.")
  except Exception as e:
    status_var.set(f"Erreur de sauvegarde : {e}")

def add_task():
  task = entry_var.get().strip()
  if not task:
    status_var.set("Erreur : la tâche est vide.")
    return
  tasks.append(task)
  listbox.insert(tk.END, task)
  entry_var.set("")
  save_tasks(DATA_FILE, tasks)

def remove_selected(event=None):
  selection = listbox.curselection()
  if not selection:
    status_var.set("Aucune tâche sélectionnée.")
    return
  for index in reversed(selection):
    tasks.pop(index)
    listbox.delete(index)
  save_tasks(DATA_FILE, tasks)
  status_var.set("Tâche(s) supprimée(s).")

def on_closing():
  # Sauvegarde finale avant fermeture
  save_tasks(DATA_FILE, tasks)
  root.destroy()

# Création de l'interface
root = tk.Tk()
root.title("Todo - Chapitre 3 (Persistance)")

entry_var = tk.StringVar()
status_var = tk.StringVar()

label = tk.Label(root, text="Nouvelle tâche :")
entry = tk.Entry(root, textvariable=entry_var, width=50)
add_button = tk.Button(root, text="Ajouter", command=add_task)
remove_button = tk.Button(root, text="Supprimer sélection", command=remove_selected)
listbox = tk.Listbox(root, selectmode=tk.EXTENDED, height=10, width=60)
status_label = tk.Label(root, textvariable=status_var, fg="blue")

label.pack(padx=8, pady=(8, 0))
entry.pack(padx=8, pady=4)
add_button.pack(padx=8, pady=4)
remove_button.pack(padx=8, pady=4)
listbox.pack(padx=8, pady=(4, 8))
status_label.pack(padx=8, pady=(0, 8))

# Bindings
entry.bind("<Return>", lambda e: add_task())
listbox.bind("<Double-Button-1>", lambda e: remove_selected())

# Chargement initial
tasks = load_tasks(DATA_FILE)
for t in tasks:
  listbox.insert(tk.END, t)

# Handler de fermeture pour sauvegarde propre
root.protocol("WM_DELETE_WINDOW", on_closing)

root.mainloop()