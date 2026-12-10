
from Terrain import Terrain, Case

class StrategieReseau:
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        return -1, {}, []


class StrategieReseauManuelle(StrategieReseau):

    def afficher_terrain_reseau(self, t, noeuds):

        # Couleurs ANSI
        VERT = "\033[92m"
        JAUNE = "\033[93m"
        ROUGE = "\033[91m"
        BLEU = "\033[94m"
        RESET = "\033[0m"

        positions = list(noeuds.values())

        for ligne, l in enumerate(t.cases):

            for colonne, c in enumerate(l):

                position = (ligne, colonne)

                if c == Case.ENTREE:
                    print(VERT + "E" + RESET, end="")

                elif c == Case.CLIENT:
                    print(JAUNE + "C" + RESET, end="")

                elif c == Case.OBSTACLE:

                    if position in positions:
                        print(ROUGE + "T" + RESET, end="")
                    else:
                        print(ROUGE + "X" + RESET, end="")

                elif c == Case.VIDE:

                    if position in positions:
                        print(BLEU + "+" + RESET, end="")
                    else:
                        print("~", end="")

            print()

    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:

        print("\n========== CONFIGURATION MANUELLE ==========")

        # 1. Recuperer la position de l'entree
        position_entree = t.get_entree()

        if position_entree == (-1, -1):
            print("Erreur : aucune entree sur le terrain.")
            return -1, {}, []

        # 2. Creer automatiquement le noeud d'entree
        noeud_entree = 0

        noeuds = {0: position_entree}
        arcs = []

        prochain_id = 1

        # 3. Afficher automatiquement le terrain initial
        print("\nPosition de l'entree :", position_entree)

        print("\nTerrain initial :")
        t.afficher()

        # 4. Menu principal
        while True:

            print("\n========== MENU PRINCIPAL ==========")
            print("1. Ajouter un noeud")
            print("2. Ajouter un arc")
            print("3. Afficher le terrain avec les noeuds")
            print("4. Afficher les noeuds et les arcs")
            print("5. Terminer la configuration")

            choix = input("\nVotre choix : ").strip()
            if choix == "1":

                try:
                    ligne = int(input("Ligne : "))
                    colonne = int(input("Colonne : "))

                except ValueError:
                    print("Veuillez saisir des nombres entiers.")
                    continue

                if not (0 <= ligne < t.hauteur and 0 <= colonne < t.largeur):
                    print("Erreur : coordonnees hors du terrain.")
                    continue

                position = (ligne, colonne)

                if position in noeuds.values():
                    print("Erreur : un noeud existe deja a cette position.")
                    continue

                noeuds[prochain_id] = position

                print("Noeud", prochain_id, "ajoute.")

                prochain_id += 1

            elif choix == "2":

                print("\nNoeuds disponibles :")

                for identifiant, position in noeuds.items():
                    print(identifiant, ":", position)

                try:
                    n1 = int(input("Premier noeud : "))
                    n2 = int(input("Deuxieme noeud : "))

                except ValueError:
                    print("Veuillez saisir des identifiants entiers.")
                    continue

                if n1 not in noeuds or n2 not in noeuds:
                    print("Erreur : un des noeuds n'existe pas.")
                    continue

                if n1 == n2:
                    print("Erreur : un noeud ne peut pas etre relie a lui-meme.")
                    continue

                p1 = noeuds[n1]
                p2 = noeuds[n2]

                distance = (
                    abs(p1[0] - p2[0])
                    + abs(p1[1] - p2[1])
                )

                if distance != 1:
                    print("Erreur : les deux noeuds doivent etre voisins.")
                    continue

                arc = (min(n1, n2), max(n1, n2))

                if arc in arcs:
                    print("Erreur : cet arc existe deja.")
                    continue

                arcs.append(arc)

                print("Arc ajoute.")

            elif choix == "3":

                print("\nTerrain avec les noeuds :")
                self.afficher_terrain_reseau(t, noeuds)

            elif choix == "4":

                print("\nNoeud entree :", noeud_entree)

                print("\nNoeuds :")

                for identifiant, position in noeuds.items():
                    print(identifiant, ":", position)

                print("\nArcs :")

                for arc in arcs:
                    print(arc)


            elif choix == "5":

                print("\nConfiguration terminee.")

                break

            else:
                print("Choix invalide. Veuillez choisir entre 1 et 5.")


        print("\n========== RESULTAT FINAL ==========")

        print("\nTerrain final avec les noeuds :")
        self.afficher_terrain_reseau(t, noeuds)

        print("\nNoeud entree :", noeud_entree)

        print("\nNoeuds :")
        print(noeuds)

        print("\nArcs :")
        print(arcs)

        return noeud_entree, noeuds, arcs

class StrategieReseauAuto(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        # TODO
        return -1, {}, []

