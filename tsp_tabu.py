import random
from collections import deque

def calculer_distance_totale(solution, matrice_distances):
    distance_totale = 0
    for i in range(len(solution) - 1):
        distance_totale += matrice_distances[solution[i]][solution[i + 1]]
    distance_totale += matrice_distances[solution[-1]][solution[0]]
    return distance_totale

def generer_voisins(solution):
    voisins = []
    for i in range(len(solution)):
        for j in range(i + 1, len(solution)):
            voisin = solution[:]
            voisin[i], voisin[j] = voisin[j], voisin[i]
            voisins.append(voisin)
    return voisins

def tabu_search(matrice_distances, nombre_iterations, taille_tabu):
    nombre_villes = len(matrice_distances)
    solution_actuelle = list(range(nombre_villes))
    random.shuffle(solution_actuelle)

    meilleure_solution = solution_actuelle[:]
    meilleure_distance = calculer_distance_totale(solution_actuelle, matrice_distances)
    tabu_list = deque(maxlen=taille_tabu)

    for _ in range(nombre_iterations):
        voisins = generer_voisins(solution_actuelle)
        voisins = [v for v in voisins if v not in tabu_list]
        if not voisins:
            break
        meilleur_voisin = min(voisins, key=lambda x: calculer_distance_totale(x, matrice_distances))
        distance_voisin = calculer_distance_totale(meilleur_voisin, matrice_distances)
        if distance_voisin < meilleure_distance:
            meilleure_solution = meilleur_voisin[:]
            meilleure_distance = distance_voisin
        solution_actuelle = meilleur_voisin
        tabu_list.append(solution_actuelle)
    return meilleure_solution, meilleure_distance

if __name__ == "__main__":
    matrice_distances = [
        [0, 2, 2, 7, 15, 2, 5, 7, 6, 5],
        [2, 0, 10, 4, 7, 3, 15, 8, 2, 1],
        [2, 10, 0, 14, 6, 7, 13, 15, 8, 2],
        [7, 4, 14, 0, 2, 13, 7, 3, 15, 8],
        [15, 7, 6, 2, 0, 15, 3, 2, 7, 4],
        [2, 3, 7, 13, 15, 0, 7, 2, 10, 5],
        [5, 15, 13, 7, 3, 7, 0, 2, 1, 3],
        [7, 8, 15, 3, 2, 2, 2, 0, 1, 10],
        [6, 2, 8, 15, 7, 10, 1, 1, 0, 15],
        [5, 1, 2, 8, 4, 5, 3, 10, 15, 0]
    ]

    nombre_iterations = 1000
    taille_tabu = 50

    meilleure_solution, meilleure_distance = tabu_search(matrice_distances, nombre_iterations, taille_tabu)
    print("=== Résultat TABOU ===")
    print("Meilleure solution trouvée:", meilleure_solution)
    print("Distance minimale:", meilleure_distance)
