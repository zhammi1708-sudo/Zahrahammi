import csv


def charger_livres():
    livres = []
    try:
        with open("livres.csv", "r") as f:
            reader = csv.DictReader(f)
            for ligne in reader:
                livres.append(ligne)
    except:
        pass
    return livres

def sauvegarder_livres(liste):
    with open("livres.csv", "w", newline="") as f:
        champs = ["id", "titre", "auteur", "annee"]
        writer = csv.DictWriter(f, fieldnames=champs)
        writer.writeheader()
        writer.writerows(liste)

def ajouter_livre(liste, livre):
    liste.append(livre)
    sauvegarder_livres(liste)

def supprimer_livre(liste, index):
    liste.pop(index)
    sauvegarder_livres(liste)