class GestionnaireContacts:
    def __init__(self):
        self.contacts = {}
    
    def ajouter_contact(self, nom, **infos):
        """Ajoute un contact avec ses informations"""
        self.contacts[nom] = infos
        print(f"✅ Contact {nom} ajouté")
    
    def modifier_contact(self, nom, **nouvelles_infos):
        """Modifie les informations d'un contact"""
        if nom in self.contacts:
            self.contacts[nom].update(nouvelles_infos)
            print(f"✅ Contact {nom} modifié")
        else:
            print(f"❌ Contact {nom} non trouvé")
    
    def supprimer_contact(self, nom):
        """Supprime un contact"""
        if nom in self.contacts:
            del self.contacts[nom]
            print(f"✅ Contact {nom} supprimé")
        else:
            print(f"❌ Contact {nom} non trouvé")
    
    def rechercher_contact(self, nom):
        """Recherche un contact"""
        return self.contacts.get(nom, "Contact non trouvé")
    
    def lister_contacts(self):
        """Liste tous les contacts"""
        if not self.contacts:
            print("Aucun contact enregistré")
            return
        
        print("\n📞 LISTE DES CONTACTS :")
        for nom, infos in self.contacts.items():
            print(f"\n{nom} :")
            for cle, valeur in infos.items():
                print(f"  {cle}: {valeur}")
    
    def rechercher_par_ville(self, ville):
        """Trouve tous les contacts d'une ville"""
        resultats = {
            nom: infos for nom, infos in self.contacts.items() 
            if infos.get("ville", "").lower() == ville.lower()
        }
        return resultats

# Utilisation du gestionnaire
gestionnaire = GestionnaireContacts()

gestionnaire.ajouter_contact("Alice", 
                           telephone="01.23.45.67.89", 
                           email="alice@email.com", 
                           ville="Paris")

gestionnaire.ajouter_contact("Bob", 
                           telephone="01.98.76.54.32", 
                           email="bob@email.com", 
                           ville="Lyon")

gestionnaire.lister_contacts()

# Recherche par ville
parisiens = gestionnaire.rechercher_par_ville("Paris")
print(f"\nContacts à Paris : {list(parisiens.keys())}")