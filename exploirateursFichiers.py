import tkinter as tk
from tkinter import ttk, messagebox
import os, shutil, subprocess, sys

class Explorateur(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Explorateur de Fichiers')
        self.geometry('900x600')
        self.chemin_actuel = os.path.expanduser('~')  # Dossier personnel
        self._construire_ui()
        self.naviguer(self.chemin_actuel)

    def _construire_ui(self):
        # Barre d'adresse
        barre = tk.Frame(self, bg='#e0e0e0', pady=4)
        barre.pack(fill=tk.X, padx=5)

        tk.Button(barre, text='⬆ Parent',
                  command=self.remonter).pack(side=tk.LEFT, padx=5)

        self.var_chemin = tk.StringVar()
        champ = tk.Entry(barre, textvariable=self.var_chemin,
                         font=('Arial', 11), width=60)
        champ.pack(side=tk.LEFT, fill=tk.X, expand=True)
        champ.bind('<Return>', lambda e: self.naviguer(self.var_chemin.get()))

        # Arborescence (TreeView)
        cols = ('nom', 'taille', 'type', 'modifié')
        self.arbre = ttk.Treeview(self, columns=cols, show='headings')
        for col, larg, libelle in [
            ('nom',200,'Nom'), ('taille',100,'Taille'),
            ('type',80,'Type'), ('modifié',180,'Modifié')
        ]:
            self.arbre.heading(col, text=libelle)
            self.arbre.column(col, width=larg)
        self.arbre.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.arbre.bind('<Double-1>', self._double_clic)

    def naviguer(self, chemin):
        if not os.path.isdir(chemin):
            messagebox.showerror('Erreur', f'Dossier introuvable : {chemin}')
            return
        self.chemin_actuel = chemin
        self.var_chemin.set(chemin)
        self.arbre.delete(*self.arbre.get_children())
        for entree in sorted(os.listdir(chemin)):
            chemin_complet = os.path.join(chemin, entree)
            stat = os.stat(chemin_complet)
            est_dir = os.path.isdir(chemin_complet)
            taille = '—' if est_dir else f'{stat.st_size:,} o'
            type_  = 'Dossier' if est_dir else os.path.splitext(entree)[1] or 'Fichier'
            from datetime import datetime
            modif = datetime.fromtimestamp(stat.st_mtime).strftime('%d/%m/%Y %H:%M')
            prefixe = '📁 ' if est_dir else '📄 '
            self.arbre.insert('','end', values=(prefixe+entree, taille, type_, modif))

    def remonter(self):
        parent = os.path.dirname(self.chemin_actuel)
        if parent != self.chemin_actuel:
            self.naviguer(parent)

    def _double_clic(self, event):
        sel = self.arbre.selection()
        if not sel: return
        nom = self.arbre.item(sel[0])['values'][0].replace('📁 ','').replace('📄 ','')
        chemin = os.path.join(self.chemin_actuel, nom)
        if os.path.isdir(chemin):
            self.naviguer(chemin)

if __name__ == '__main__':
    Explorateur().mainloop()

