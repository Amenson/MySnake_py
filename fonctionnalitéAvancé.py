import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime, date, timedelta
import json
from pathlib import Path
import itertools

DATA_FILE = Path("tasks.json")
_id_counter = itertools.count(1)

# --- Modèle et utilitaires ---
def next_id():
  return next(_id_counter)

def parse_date(s):
  if not s:
    return None
  try:
    return datetime.strptime(s, "%Y-%m-%d").date()
  except ValueError:
    return None

def format_date(d):
  return d.isoformat() if isinstance(d, date) else ""

def load_tasks(path):
  try:
    with path.open("r", encoding="utf-8") as f:
      data = json.load(f)
    # Normaliser les ids et dates
    tasks = []
    for item in data:
      item.setdefault("id", next_id())
      item["due"] = item.get("due")
      tasks.append(item)
    return tasks
  except Exception:
    return []

def save_tasks(path, tasks):
  try:
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as f:
      json.dump(tasks, f, ensure_ascii=False, indent=2)
    tmp.replace(path)
  except Exception:
    pass

def filter_tasks(tasks, query):
  q = (query or "").strip().lower()
  if not q:
    return list(tasks)
  return [t for t in tasks if q in t.get("text","").lower()]

def sort_by_due(tasks):
  def keyfn(t):
    d = parse_date(t.get("due"))
    # Les None viennent après les dates valides
    return (d is None, d or date.max)
  return sorted(tasks, key=keyfn)

def sort_by_priority(tasks):
  order = {"high": 0, "medium": 1, "low": 2}
  return sorted(tasks, key=lambda t: order.get(t.get("priority","medium"), 1))

# --- Application ---
tasks = []

def task_label(task):
  # Indicateur visuel simple en prefixe
  d = parse_date(task.get("due"))
  if d and d < date.today():
    prefix = "[RETARD] "
  elif d and d <= date.today() + timedelta(days=3):
    prefix = "[Bientôt] "
  else:
    prefix = ""
  pr = task.get("priority","medium")
  return f"{prefix}{task['text']} ({pr}) {format_date(d)}".strip()

def refresh_listbox(view=None):
  listbox.delete(0, tk.END)
  for t in (view if view is not None else tasks):
    listbox.insert(tk.END, task_label(t))

def add_task():
  text = entry_var.get().strip()
  if not text:
    status_var.set("Erreur : tâche vide.")
    return
  task = {
    "id": next_id(),
    "text": text,
    "priority": "medium",
    "due": None,
    "done": False
  }
  tasks.append(task)
  save_tasks(DATA_FILE, tasks)
  entry_var.set("")
  apply_current_view()
  status_var.set("Tâche ajoutée.")

def edit_selected():
  sel = listbox.curselection()
  if not sel:
    status_var.set("Aucune sélection.")
    return
  idx = sel[0]
  task = current_view()[idx]
  # Dialogues pour modifier
  new_text = simpledialog.askstring("Modifier tâche", "Texte :", initialvalue=task["text"])
  if new_text is None:
    return
  new_prio = simpledialog.askstring("Priorité", "Entrez : low, medium ou high", initialvalue=task.get("priority","medium"))
  new_due = simpledialog.askstring("Échéance", "YYYY-MM-DD (laissez vide pour aucune)", initialvalue=task.get("due") or "")
  # Validation
  new_due_parsed = parse_date(new_due) if new_due else None
  if new_due and new_due_parsed is None:
    messagebox.showerror("Erreur", "Format de date invalide. Utilisez YYYY-MM-DD.")
    return
  task["text"] = new_text.strip()
  task["priority"] = new_prio if new_prio in ("low","medium","high") else "medium"
  task["due"] = format_date(new_due_parsed) if new_due_parsed else None
  save_tasks(DATA_FILE, tasks)
  apply_current_view()
  status_var.set("Tâche modifiée.")

def remove_selected():
  sel = listbox.curselection()
  if not sel:
    status_var.set("Aucune sélection.")
    return
  if not messagebox.askyesno("Confirmer", "Supprimer la(les) tâche(s) sélectionnée(s) ?"):
    return
  # Supprimer depuis la vue actuelle : retrouver par id
  for idx in reversed(sel):
    t = current_view()[idx]
    tasks[:] = [x for x in tasks if x["id"] != t["id"]]
  save_tasks(DATA_FILE, tasks)
  apply_current_view()
  status_var.set("Tâche(s) supprimée(s).")

# Filtrage/tri UI helpers
_filter_query = ""
_sort_mode = None  # 'due' or 'priority' or None

def current_view():
  view = filter_tasks(tasks, _filter_query)
  if _sort_mode == "due":
    view = sort_by_due(view)
  elif _sort_mode == "priority":
    view = sort_by_priority(view)
  return view

def apply_current_view():
  refresh_listbox(current_view())

def on_search_change(*args):
  global _filter_query
  _filter_query = search_var.get()
  apply_current_view()

def set_sort(mode):
  global _sort_mode
  _sort_mode = mode
  apply_current_view()

# --- UI setup ---
root = tk.Tk()
root.title("Todo - Chapitre 5 (Avancé & Distribution)")
root.geometry("700x500")

main = ttk.Frame(root, padding=10)
main.grid(row=0, column=0, sticky="nsew")
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
main.columnconfigure(1, weight=1)
main.rowconfigure(1, weight=1)

entry_var = tk.StringVar()
search_var = tk.StringVar()
status_var = tk.StringVar()

ttk.Label(main, text="Nouvelle tâche :").grid(row=0, column=0, sticky="w")
entry = ttk.Entry(main, textvariable=entry_var)
entry.grid(row=0, column=1, sticky="ew", padx=5)
ttk.Button(main, text="Ajouter", command=add_task).grid(row=0, column=2, padx=5)
ttk.Button(main, text="Modifier", command=edit_selected).grid(row=0, column=3, padx=5)
ttk.Button(main, text="Supprimer", command=remove_selected).grid(row=0, column=4, padx=5)

ttk.Label(main, text="Chercher :").grid(row=1, column=0, sticky="w", pady=(10,0))
search_entry = ttk.Entry(main, textvariable=search_var)
search_entry.grid(row=1, column=1, sticky="ew", pady=(10,0))
ttk.Button(main, text="Trier par échéance", command=lambda: set_sort("due")).grid(row=1, column=2, padx=5, pady=(10,0))
ttk.Button(main, text="Trier par priorité", command=lambda: set_sort("priority")).grid(row=1, column=3, padx=5, pady=(10,0))
ttk.Button(main, text="Réinitialiser tri", command=lambda: set_sort(None)).grid(row=1, column=4, padx=5, pady=(10,0))

list_frame = ttk.Frame(main)
list_frame.grid(row=2, column=0, columnspan=5, sticky="nsew", pady=(10,0))
main.rowconfigure(2, weight=1)

listbox = tk.Listbox(list_frame, selectmode=tk.EXTENDED)
scroll = ttk.Scrollbar(list_frame, orient="vertical", command=listbox.yview)
listbox.config(yscrollcommand=scroll.set)
listbox.grid(row=0, column=0, sticky="nsew")
scroll.grid(row=0, column=1, sticky="ns")
list_frame.rowconfigure(0, weight=1)
list_frame.columnconfigure(0, weight=1)

status_label = ttk.Label(main, textvariable=status_var, foreground="blue")
status_label.grid(row=3, column=0, columnspan=5, sticky="w", pady=(8,0))

# Bindings
search_var.trace_add("write", on_search_change)
entry.bind("<Return>", lambda e: add_task())
listbox.bind("<Double-Button-1>", lambda e: edit_selected())
root.bind("<Control-n>", lambda e: entry.focus_set())
root.bind("<Delete>", lambda e: remove_selected())
root.bind("<Control-q>", lambda e: root.quit())

# Load initial data
tasks = load_tasks(DATA_FILE)
# Initialize id counter to avoid collisions
existing_ids = [t.get("id", 0) for t in tasks]
if existing_ids:
  # Advance the counter
  for _ in range(max(existing_ids)):
    try:
      next(_id_counter)
    except StopIteration:
      break

apply_current_view()
entry.focus_set()

root.mainloop()