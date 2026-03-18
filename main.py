import tkinter as tk

def main():
    print("Démarrage de l'application Todo List...")
    
    root = tk.Tk()
    root.title("Ma Todo List")
    root.geometry("600x450")
    root.configure(bg='#e6e6e6')
    root.eval('tk::PlaceWindow . center')
    
    print("Application lancée avec succès !")
    root.mainloop()
    
    print("Application fermée.")

if __name__ == "__main__":
    main()