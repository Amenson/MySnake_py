import tkinter as tk

# Liste en mémoire qui contient les tâches
tasks = []

def add_task():
  task = entry_var.get().strip()
  if not task:
    # Ne pas ajouter de tâches vides
    status_var.set("Erreur : la tâche est vide.")
    return
  # Ajouter à la liste en mémoire
  tasks.append(task)
  # Ajouter à la Listbox (affichage)
  listbox.insert(tk.END, task)
  # Vider l'Entry et reset du message
  entry_var.set("")
  status_var.set("Tâche ajoutée.")

def remove_selected(event=None):
  selection = listbox.curselection()
  if not selection:
    status_var.set("Aucune tâche sélectionnée.")
    return
  # Si plusieurs sélections, on supprime de la dernière à la première
  for index in reversed(selection):
    # Mettre à jour la liste en mémoire
    tasks.pop(index)
    # Supprimer de la Listbox
    listbox.delete(index)
  status_var.set("Tâche(s) supprimée(s).")

def on_double_click(event):
  # Exemple : suppression au double-clic
  remove_selected()

root = tk.Tk()
root.title("Todo - Chapitre 2")

# Variables liées aux widgets
entry_var = tk.StringVar()
status_var = tk.StringVar()

# Widgets
label = tk.Label(root, text="Nouvelle tâche :")
entry = tk.Entry(root, textvariable=entry_var, width=50)
add_button = tk.Button(root, text="Ajouter", command=add_task)
remove_button = tk.Button(root, text="Supprimer sélection", command=remove_selected)
listbox = tk.Listbox(root, selectmode=tk.EXTENDED, height=10, width=60)
status_label = tk.Label(root, textvariable=status_var, fg="red")

# Placement
label.pack(padx=8, pady=(8, 0))
entry.pack(padx=8, pady=4)
add_button.pack(padx=8, pady=4)
remove_button.pack(padx=8, pady=4)
listbox.pack(padx=8, pady=(4, 8))
status_label.pack(padx=8, pady=(0, 8))

# Bindings : Enter pour ajouter, double-clic pour supprimer
entry.bind("<Return>", lambda e: add_task())
listbox.bind("<Double-Button-1>", on_double_click)

root.mainloop()