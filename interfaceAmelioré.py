import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
from pathlib import Path

DATA_FILE = Path("tasks.json")
tasks = []

# --- Persistance simple (from chapter 3) ---
def load_tasks(path: Path):
  try:
    with path.open("r", encoding="utf-8") as f:
      data = json.load(f)
    return data if isinstance(data, list) else []
  except Exception:
    return []

def save_tasks(path: Path, data):
  try:
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as f:
      json.dump(data, f, ensure_ascii=False, indent=2)
    tmp.replace(path)
  except Exception:
    status_var.set("Erreur de sauvegarde.")

# --- Fonctions UI ---
def add_task(event=None):
  task = entry_var.get().strip()
  if not task:
    status_var.set("Erreur : la tâche est vide.")
    return
  tasks.append(task)
  listbox.insert(tk.END, task)
  entry_var.set("")
  save_tasks(DATA_FILE, tasks)
  status_var.set("Tâche ajoutée.")

def remove_selected(event=None):
  sel = listbox.curselection()
  if not sel:
    status_var.set("Aucune sélection.")
    return
  if not messagebox.askyesno("Confirmer la suppression", "Supprimer la tâche sélectionnée ?"):
    return
  for idx in reversed(sel):
    tasks.pop(idx)
    listbox.delete(idx)
  save_tasks(DATA_FILE, tasks)
  status_var.set("Tâche(s) supprimée(s).")

def focus_new(event=None):
  entry.focus_set()
  entry.select_range(0, tk.END)

def on_quit(event=None):
  if messagebox.askokcancel("Quitter", "Voulez-vous quitter l'application ?"):
    save_tasks(DATA_FILE, tasks)
    root.destroy()

# --- Interface ---
root = tk.Tk()
root.title("Todo - Chapitre 4 (UI/UX)")

# Styles ttk
style = ttk.Style()
# Utiliser un thème moderne si disponible
if "clam" in style.theme_names():
  style.theme_use("clam")

# Variables
entry_var = tk.StringVar()
status_var = tk.StringVar()

# Cadre principal
main = ttk.Frame(root, padding=10)
main.grid(row=0, column=0, sticky="nsew")

# Configurer la grille du root pour être responsive
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

# Ligne d'entrée et boutons
label = ttk.Label(main, text="Nouvelle tâche :")
entry = ttk.Entry(main, textvariable=entry_var)
add_btn = ttk.Button(main, text="Ajouter", command=add_task)
del_btn = ttk.Button(main, text="Supprimer", command=remove_selected)

label.grid(row=0, column=0, sticky="w", padx=(0,5))
entry.grid(row=0, column=1, sticky="ew")
add_btn.grid(row=0, column=2, padx=5)
del_btn.grid(row=0, column=3, padx=5)

# Liste et scrollbar dans un frame dédié
list_frame = ttk.Frame(main)
list_frame.grid(row=1, column=0, columnspan=4, sticky="nsew", pady=(10,0))
main.rowconfigure(1, weight=1)
main.columnconfigure(1, weight=1)

listbox = tk.Listbox(list_frame, selectmode=tk.EXTENDED)
scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=listbox.yview)
listbox.config(yscrollcommand=scrollbar.set)

listbox.grid(row=0, column=0, sticky="nsew")
scrollbar.grid(row=0, column=1, sticky="ns")
list_frame.rowconfigure(0, weight=1)
list_frame.columnconfigure(0, weight=1)

# Status
status_label = ttk.Label(main, textvariable=status_var, foreground="blue")
status_label.grid(row=2, column=0, columnspan=4, sticky="w", pady=(8,0))

# Bindings clavier
root.bind("<Control-n>", lambda e: focus_new())
root.bind("<Delete>", lambda e: remove_selected())
root.bind("<Control-q>", lambda e: on_quit())
entry.bind("<Return>", lambda e: add_task())
listbox.bind("<Double-Button-1>", lambda e: remove_selected())

# Chargement initial
tasks = load_tasks(DATA_FILE)
for t in tasks:
  listbox.insert(tk.END, t)

# Gestion de la fermeture (confirmation + sauvegarde)
root.protocol("WM_DELETE_WINDOW", on_quit)

# Focus initial
entry.focus_set()

root.mainloop()