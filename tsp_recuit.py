import random
import math

def calculer_distance_totale(solution, matrice_distances):
    distance_totale = 0
    for i in range(len(solution) - 1):
        distance_totale += matrice_distances[solution[i]][solution[i + 1]]
    distance_totale += matrice_distances[solution[-1]][solution[0]]
    return distance_totale

def recuit_simule(matrice_distances, temperature_initiale, refroidissement, iterations):
    nombre_villes = len(matrice_distances)
    solution_actuelle = list(range(nombre_villes))
    random.shuffle(solution_actuelle)
    meilleure_solution = solution_actuelle[:]
    meilleure_distance = calculer_distance_totale(solution_actuelle, matrice_distances)
    temperature = temperature_initiale

    for _ in range(iterations):
        i, j = random.sample(range(nombre_villes), 2)
        nouvelle_solution = solution_actuelle[:]
        nouvelle_solution[i], nouvelle_solution[j] = nouvelle_solution[j], nouvelle_solution[i]

        distance_actuelle = calculer_distance_totale(solution_actuelle, matrice_distances)
        distance_nouvelle = calculer_distance_totale(nouvelle_solution, matrice_distances)
        delta = distance_nouvelle - distance_actuelle

        if delta < 0 or random.random() < math.exp(-delta / temperature):
            solution_actuelle = nouvelle_solution[:]
            if distance_nouvelle < meilleure_distance:
                meilleure_solution = nouvelle_solution[:]
                meilleure_distance = distance_nouvelle
        temperature *= refroidissement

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

    temperature_initiale = 1000
    refroidissement = 0.995
    iterations = 10000

    meilleure_solution, meilleure_distance = recuit_simule(matrice_distances, temperature_initiale, refroidissement, iterations)
    print("=== Résultat RECUIT SIMULÉ ===")
    print("Meilleure solution trouvée:", meilleure_solution)
    print("Distance minimale:", meilleure_distance)
