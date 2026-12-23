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
        
