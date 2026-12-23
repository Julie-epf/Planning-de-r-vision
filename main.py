taches = []

def afficher_menu():
    print("\n=== ORGANISATEUR DE DEVOIRS ===")
    print("1. Ajouter un devoir ou une revision")
    print("2. Afficher les taches")
    print("3. Marquer une tache comme faite")
    print("4. Quitter")

while True:
    afficher_menu()
    choix = input("Votre choix (1-4) : ").strip()
    if choix == "4":
        print("Bon courage pour tes revisions !")
        break
    else:
        print("Option en cours de preparation.")
        
def ajouter_tache():
    matiere = input("Matiere (ex. Maths, Histoire, Anglais) : ").strip()
    if not matiere:
        print("Erreur : la matiere est obligatoire.")
        return
    titre = input("Devoir ou chapitre a reviser : ").strip()
    if not titre:
        print("Erreur : la description est obligatoire.")
        return
    taches.append({
        "matiere": matiere,
        "titre": titre,
        "faite": False
    })
    print("Tache ajoutee.")
    
