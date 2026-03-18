import tkinter as tk

def create_main_window():
    root = tk.Tk()
    root.title("Todo List - Gestionnaire de tâches")
    root.geometry("500x400")
    root.configure(bg='#f0f0f0')
    
    # Centrer la fenêtre sur l'écran
    root.eval('tk::PlaceWindow . center')
    
    # Empêcher le redimensionnement (optionnel)
    root.resizable(False, False)
    
    return root

# Création et affichage de la fenêtre
window = create_main_window()
window.mainloop()