import heapq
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

        position_entree = t.get_entree()

        if position_entree == (-1, -1):
            print("Erreur : aucune entree sur le terrain.")
            return -1, {}, []

        noeud_entree = 0

        noeuds = {0: position_entree}
        arcs = []

        prochain_id = 1

        # 3. Afficher automatiquement le terrain initial
        print("\nPosition de l'entree :", position_entree)

        print("\nTerrain initial :")
        t.afficher()

      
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

        print("\n========== CONFIGURATION AUTOMATIQUE ==========")

        # 1. Recuperer l'entree et les clients
        position_entree = t.get_entree()
        clients = t.get_clients()

        if position_entree == (-1, -1):
            print("Erreur : aucune entree sur le terrain.")
            return -1, {}, []

        if not clients:
            print("Aucun client sur le terrain.")
            return -1, {}, []

        # 2. Initialiser le reseau
        noeud_entree = 0

        noeuds = {
            0: position_entree
        }

        arcs = []

        prochain_id = 1

        # Cout de placement d'un noeud
        def cout_noeud(position):

            ligne, colonne = position

            if t.cases[ligne][colonne] == Case.OBSTACLE:
                return 2

            return 1

        # 3. Raccorder progressivement tous les clients
        while True:

            positions_existantes = set(noeuds.values())

            clients_non_connectes = [
                client for client in clients
                if client not in positions_existantes
            ]

            if not clients_non_connectes:
                break

            # 4. Dijkstra multi-source
            distances = {}
            predecesseurs = {}

            file = []

            # Tous les noeuds existants sont des points de depart
            for identifiant, position in noeuds.items():

                distances[position] = 0

                heapq.heappush(
                    file,
                    (0, position)
                )

            client_trouve = None

            while file:

                distance, position = heapq.heappop(file)

                if distance != distances[position]:
                    continue

                # Un client non encore connecte est atteint
                if position in clients_non_connectes:
                    client_trouve = position
                    break

                ligne, colonne = position

                voisins = [
                    (ligne - 1, colonne),
                    (ligne + 1, colonne),
                    (ligne, colonne - 1),
                    (ligne, colonne + 1)
                ]

                for voisin in voisins:

                    l, c = voisin

                    # Verifier les limites du terrain
                    if not (0 <= l < t.hauteur and
                            0 <= c < t.largeur):
                        continue

                    # Cout de l'arc + cout du nouveau noeud
                    cout = 1.5

                    if voisin not in positions_existantes:
                        cout += cout_noeud(voisin)

                    nouvelle_distance = distance + cout

                    if (voisin not in distances or
                            nouvelle_distance < distances[voisin]):

                        distances[voisin] = nouvelle_distance
                        predecesseurs[voisin] = position

                        heapq.heappush(
                            file,
                            (nouvelle_distance, voisin)
                        )

            if client_trouve is None:
                print("Impossible de raccorder un client.")
                return -1, {}, []

            # 5. Reconstruire le chemin trouve
            chemin = []

            position = client_trouve

            while position in predecesseurs:
                chemin.append(position)
                position = predecesseurs[position]

            chemin.append(position)

            chemin.reverse()

            # 6. Ajouter les nouveaux noeuds et les arcs
            for position in chemin:

                if position not in noeuds.values():

                    noeuds[prochain_id] = position

                    prochain_id += 1

            # Construire les arcs entre les noeuds consecutifs
            identifiants = {
                position: identifiant
                for identifiant, position in noeuds.items()
            }

            for i in range(len(chemin) - 1):

                n1 = identifiants[chemin[i]]
                n2 = identifiants[chemin[i + 1]]

                arc = (min(n1, n2), max(n1, n2))

                if arc not in arcs:
                    arcs.append(arc)

            print("Client raccorde :", client_trouve)

        # 7. Afficher le resultat
        print("\n========== RESULTAT AUTOMATIQUE ==========")

        print("\nNoeud entree :", noeud_entree)

        print("\nNoeuds :")
        print(noeuds)

        print("\nArcs :")
        print(arcs)

        print("\nNombre de noeuds :", len(noeuds))
        print("Nombre d'arcs :", len(arcs))
        # Calcul du coût total
        cout_total = 0

        # Coût des noeuds
        for position in noeuds.values():
          cout_total += cout_noeud(position)

        # Coût des arcs
        cout_total += len(arcs) * 1.5

        print("\nCoût des noeuds :", sum(cout_noeud(p) for p in noeuds.values()), "M€")
        print("Coût des arcs :", len(arcs) * 1.5, "M€")
        print("Coût total du réseau :", cout_total, "M€")
        return noeud_entree, noeuds, arcs



