import random
import os

MOTS = [
    "python", "programmation", "ordinateur", "clavier", "ecran",
    "internet", "algorithme", "variable", "fonction", "boucle",
    "elephant", "girafe", "crocodile", "papillon", "hibou",
    "montagne", "riviere", "foret", "desert", "volcan",
    "chocolat", "fromage", "baguette", "crepe", "croissant",
    "aventure", "mystere", "tresor", "pirate", "dragon",
]

PENDU = [
    """
  +---+
  |   |
      |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========""",
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
=========""",
]

MAX_ERREURS = len(PENDU) - 1


def effacer_ecran():
    os.system("cls" if os.name == "nt" else "clear")


def afficher_etat(mot_cache, lettres_essayees, erreurs):
    effacer_ecran()
    print(PENDU[erreurs])
    print()
    print("Mot :", " ".join(mot_cache))
    print()
    print(f"Lettres essayees : {', '.join(sorted(lettres_essayees)) if lettres_essayees else '-'}")
    print(f"Erreurs restantes : {MAX_ERREURS - erreurs}/{MAX_ERREURS}")
    print()


def jouer():
    mot = random.choice(MOTS)
    mot_cache = ["_"] * len(mot)
    lettres_essayees = set()
    erreurs = 0

    while True:
        afficher_etat(mot_cache, lettres_essayees, erreurs)

        if "_" not in mot_cache:
            print(f"Bravo ! Vous avez trouve le mot : {mot.upper()}")
            break

        if erreurs >= MAX_ERREURS:
            print(f"Perdu ! Le mot etait : {mot.upper()}")
            break

        saisie = input("Entrez une lettre : ").lower().strip()

        if not saisie or not saisie.isalpha() or len(saisie) != 1:
            print("Saisie invalide. Entrez une seule lettre.")
            input("Appuyez sur Entree pour continuer...")
            continue

        if saisie in lettres_essayees:
            print(f"Vous avez deja essaye '{saisie}'.")
            input("Appuyez sur Entree pour continuer...")
            continue

        lettres_essayees.add(saisie)

        if saisie in mot:
            for i, lettre in enumerate(mot):
                if lettre == saisie:
                    mot_cache[i] = saisie
        else:
            erreurs += 1
            print(f"'{saisie}' n'est pas dans le mot !")
            input("Appuyez sur Entree pour continuer...")


def main():
    while True:
        jouer()
        print()
        rejouer = input("Rejouer ? (o/n) : ").lower().strip()
        if rejouer != "o":
            print("Merci d'avoir joue ! A bientot.")
            break


if __name__ == "__main__":
    main()
