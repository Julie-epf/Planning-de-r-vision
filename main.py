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
    
def afficher_taches():
    if not taches:
        print("Aucune tache enregistree.")
        return
    print("\n--- Liste des devoirs et revisions ---")
    for index, t in enumerate(taches, start=1):
        etat = "X" if t["faite"] else " "
        print(f"{index}. [{etat}] {t['matiere']} - {t['titre']}")

def marquer_faite():
    afficher_taches()
    if not taches:
        return
    try:
        num = int(input("Numero de la tache terminee : "))
    except ValueError:
        print("Erreur : entrez un numero valide.")
        return
    if 1 <= num <= len(taches):
        taches[num - 1]["faite"] = True
        print("Tache marquee comme faite.")
    else:
        print("Numero hors limites.")
        
def lancer_organisateur():
    while True:
        afficher_menu()
        choix = input("Votre choix (1-4) : ").strip()
        if choix == "1":
            ajouter_tache()
        elif choix == "2":
            afficher_taches()
        elif choix == "3":
            marquer_faite()
        elif choix == "4":
            print("Fermeture de l'organisateur.")
            break
        else:
            print("Choix invalide, entrez un chiffre entre 1 et 4.")
            
def afficher_bilan():
    if not taches:
        print("Aucune tache a analyser.")
        return
    faites = sum(1 for t in taches if t["faite"])
    restantes = len(taches) - faites
    print(f"\nBilan : {faites} terminee(s), {restantes} restante(s) sur {len(taches)}.")

if __name__ == "__main__":
    lancer_organisateur()
    afficher_bilan()