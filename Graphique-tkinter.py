import tkinter as tk

def create_todo_app():
    """Crée la fenêtre principale de l'application Todo List"""
    root = tk.Tk()
    root.title("Todo List - Gestionnaire de tâches")
    root.geometry("600x450")
    root.configure(bg='#f5f5f5')
    
    # Centrer la fenêtre
    root.eval('tk::PlaceWindow . center')
    
    # Configuration minimale
    root.resizable(True, True)
    root.minsize(400, 300)
    
    return root

def main():
    """Fonction principale de l'application"""
    print("Démarrage de l'application Todo List...")
    
    # Création de la fenêtre principale
    app_window = create_todo_app()
    
    print("Application prête !")
    
    # Lancement de la boucle d'événements
    app_window.mainloop()
    
    print("Application fermée.")

if __name__ == "__main__":
    main()