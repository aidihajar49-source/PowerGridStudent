
from Terrain import Terrain, Case

class StrategieReseau:
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        return -1, {}, []

class StrategieReseauManuelle(StrategieReseau):

    def afficher_terrain_reseau(self, t, noeuds):

        positions = list(noeuds.values())

        for ligne, l in enumerate(t.cases):
            for colonne, c in enumerate(l):

                position = (ligne, colonne)

                if position in positions:

                    if c == Case.OBSTACLE:
                        print("T", end="")
                    elif c == Case.CLIENT:
                        print("C", end="")
                    elif c == Case.VIDE:
                        print("+", end="")
                    elif c == Case.ENTREE:
                        print("E", end="")

                else:

                    if c == Case.OBSTACLE:
                        print("X", end="")
                    elif c == Case.CLIENT:
                        print("C", end="")
                    elif c == Case.VIDE:
                        print("~", end="")
                    elif c == Case.ENTREE:
                        print("E", end="")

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

        noeuds = {
            0: position_entree
        }

        arcs = []

        prochain_id = 1

        # 3. Afficher le terrain initial
        print("\nTerrain initial :")
        t.afficher()

        # 4. Ajouter les noeuds progressivement
        while True:

            reponse = input(
                "\nVoulez-vous ajouter un noeud ? (o/n) : "
            ).strip().lower()

            if reponse == "n":
                break

            if reponse != "o":
                print("Veuillez repondre par o ou n.")
                continue

            try:
                ligne = int(input("Ligne : "))
                colonne = int(input("Colonne : "))
            except ValueError:
                print("Veuillez saisir des nombres entiers.")
                continue

            # Verifier les coordonnees
            if not (0 <= ligne < t.hauteur and 0 <= colonne < t.largeur):
                print("Erreur : coordonnees hors du terrain.")
                continue

            position = (ligne, colonne)

            # Verifier que la position est libre
            if position in noeuds.values():
                print("Erreur : un noeud existe deja a cette position.")
                continue

            # Ajouter le noeud
            noeuds[prochain_id] = position

            print("Noeud", prochain_id, "ajoute.")

            prochain_id += 1

        # 5. Afficher le terrain avec les noeuds
        print("\nTerrain avec les noeuds :")
        self.afficher_terrain_reseau(t, noeuds)

        print("\nNoeuds disponibles :")

        for identifiant, position in noeuds.items():
            print(identifiant, ":", position)

        # 6. Ajouter les arcs progressivement
        print("\n========== CONFIGURATION DES ARCS ==========")

        while True:

            reponse = input(
                "\nVoulez-vous ajouter un arc ? (o/n) : "
            ).strip().lower()

            if reponse == "n":
                break

            if reponse != "o":
                print("Veuillez repondre par o ou n.")
                continue

            try:
                n1 = int(input("Premier noeud : "))
                n2 = int(input("Deuxieme noeud : "))
            except ValueError:
                print("Veuillez saisir des identifiants entiers.")
                continue

            # Verifier l'existence des noeuds
            if n1 not in noeuds or n2 not in noeuds:
                print("Erreur : un des noeuds n'existe pas.")
                continue

            if n1 == n2:
                print("Erreur : un noeud ne peut pas etre relie a lui-meme.")
                continue

            # Recuperer les coordonnees
            p1 = noeuds[n1]
            p2 = noeuds[n2]

            # Verifier que les noeuds sont voisins
            distance = (
                abs(p1[0] - p2[0])
                + abs(p1[1] - p2[1])
            )

            if distance != 1:
                print("Erreur : les deux noeuds doivent etre voisins.")
                continue

            # Enregistrer l'arc
            arc = (min(n1, n2), max(n1, n2))

            if arc in arcs:
                print("Erreur : cet arc existe deja.")
                continue

            arcs.append(arc)

            print("Arc ajoute.")

        # 7. Afficher le resultat final
        print("\n========== RESULTAT ==========")

        print("\nNoeud entree :")
        print(noeud_entree)

        print("\nNoeuds :")
        print(noeuds)

        print("\nArcs :")
        print(arcs)

        return noeud_entree, noeuds, arcs


class StrategieReseauAuto(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        # TODO
        return -1, {}, []

