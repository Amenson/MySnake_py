import tkinter as tk
from tkinter import messagebox, ttk

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title('Gestionnaire de Tâches')
        self.root.geometry('600x500')
        self.root.configure(bg='#f0f0f0')

        self.taches = []  # Liste des tâches

        self._creer_interface()

    def _creer_interface(self):
        # ── Titre ──
        titre = tk.Label(self.root, text='📝 Mes Tâches',
                         font=('Arial', 18, 'bold'), bg='#2E75B6',
                         fg='white', pady=10)
        titre.pack(fill=tk.X)

        # ── Zone de saisie ──
        frame_saisie = tk.Frame(self.root, bg='#f0f0f0', pady=10)
        frame_saisie.pack(fill=tk.X, padx=10)

        self.champ_tache = tk.Entry(frame_saisie, font=('Arial', 12),
                                    width=40, relief=tk.GROOVE)
        self.champ_tache.pack(side=tk.LEFT, padx=(0,5))
        self.champ_tache.bind('<Return>', lambda e: self.ajouter_tache())

        btn_ajouter = tk.Button(frame_saisie, text='+ Ajouter',
                                command=self.ajouter_tache,
                                bg='#2E75B6', fg='white', font=('Arial', 11))
        btn_ajouter.pack(side=tk.LEFT)

        # ── Liste des tâches ──
        frame_liste = tk.Frame(self.root, bg='#f0f0f0')
        frame_liste.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        scrollbar = tk.Scrollbar(frame_liste)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.liste = tk.Listbox(frame_liste, font=('Arial', 11),
                                yscrollcommand=scrollbar.set,
                                selectmode=tk.SINGLE, height=15)
        self.liste.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.liste.yview)

        # ── Boutons d'action ──
        frame_actions = tk.Frame(self.root, bg='#f0f0f0', pady=8)
        frame_actions.pack()

        tk.Button(frame_actions, text='✔ Terminer',
                  command=self.terminer_tache,
                  bg='#28a745', fg='white').pack(side=tk.LEFT, padx=5)

        tk.Button(frame_actions, text='🗑 Supprimer',
                  command=self.supprimer_tache,
                  bg='#dc3545', fg='white').pack(side=tk.LEFT, padx=5)

    def ajouter_tache(self):
        texte = self.champ_tache.get().strip()
        if not texte:
            messagebox.showwarning('Attention', 'Saisissez une tâche !')
            return
        self.taches.append({'texte': texte, 'fait': False})
        self.liste.insert(tk.END, f'  ○  {texte}')
        self.champ_tache.delete(0, tk.END)

    def terminer_tache(self):
        sel = self.liste.curselection()
        if not sel: return
        idx = sel[0]
        self.taches[idx]['fait'] = True
        tache = self.taches[idx]['texte']
        self.liste.delete(idx)
        self.liste.insert(idx, f'  ✔  {tache}')
        self.liste.itemconfig(idx, fg='gray')

    def supprimer_tache(self):
        sel = self.liste.curselection()
        if not sel: return
        if messagebox.askyesno('Confirmer', 'Supprimer cette tâche ?'):
            self.liste.delete(sel[0])
            del self.taches[sel[0]]

# Point d'entrée
if __name__ == '__main__':
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()

