import random

def calculer_distance_totale(solution, matrice):
    distance = 0
    for i in range(len(solution) - 1):
        distance += matrice[solution[i]][solution[i + 1]]
    distance += matrice[solution[-1]][solution[0]]
    return distance

def initialiser_population(taille_population, nombre_villes):
    population = []
    for _ in range(taille_population):
        individu = list(range(nombre_villes))
        random.shuffle(individu)
        population.append(individu)
    return population

def selection_par_rang(population, matrice):
    population_triee = sorted(population, key=lambda ind: calculer_distance_totale(ind, matrice))
    rangs = list(range(1, len(population) + 1))
    total = sum(rangs)
    probabilites = [r / total for r in rangs]
    return random.choices(population_triee, weights=probabilites, k=2)

def croisement_simple(parent1, parent2):
    n = len(parent1)
    point = random.randint(1, n - 2)
    enfant = parent1[:point] + [g for g in parent2 if g not in parent1[:point]]
    return enfant

def croisement_double(parent1, parent2):
    n = len(parent1)
    p1, p2 = sorted(random.sample(range(n), 2))
    milieu = parent2[p1:p2]
    enfant = [g for g in parent1 if g not in milieu]
    enfant[p1:p1] = milieu
    return enfant

def croisement_uniforme(parent1, parent2):
    enfant = []
    for i in range(len(parent1)):
        enfant.append(parent1[i] if random.random() < 0.5 else parent2[i])
    unique = []
    for g in enfant:
        if g not in unique:
            unique.append(g)
    for g in range(len(parent1)):
        if g not in unique:
            unique.append(g)
    return unique

def mutation(individu):
    i, j = random.sample(range(len(individu)), 2)
    individu[i], individu[j] = individu[j], individu[i]

def algorithme_genetique_rang(matrice, generations=100, taille_pop=50, taux_mutation=0.1):
    population = initialiser_population(taille_pop, len(matrice))
    for croisement_type in ["simple", "double", "uniforme"]:
        meilleure_solution = None
        meilleure_distance = float("inf")
        for _ in range(generations):
            nouvelle_pop = []
            for _ in range(taille_pop):
                parent1, parent2 = selection_par_rang(population, matrice)
                if croisement_type == "simple":
                    enfant = croisement_simple(parent1, parent2)
                elif croisement_type == "double":
                    enfant = croisement_double(parent1, parent2)
                else:
                    enfant = croisement_uniforme(parent1, parent2)
                if random.random() < taux_mutation:
                    mutation(enfant)
                nouvelle_pop.append(enfant)
            population = nouvelle_pop
            meilleur = min(population, key=lambda ind: calculer_distance_totale(ind, matrice))
            d = calculer_distance_totale(meilleur, matrice)
            if d < meilleure_distance:
                meilleure_solution, meilleure_distance = meilleur, d
        print(f"\n--- Résultat avec Croisement {croisement_type.upper()} (Sélection Rang) ---")
        print("Meilleure solution trouvée:", meilleure_solution)
        print("Distance minimale:", meilleure_distance)


matrice_distances = [
    [0, 2, 9, 10, 1, 8, 15, 7, 6, 5],
    [2, 0, 4, 7, 3, 15, 8, 2, 10, 9],
    [9, 4, 0, 2, 6, 5, 12, 8, 3, 7],
    [10, 7, 2, 0, 9, 3, 4, 6, 8, 5],
    [1, 3, 6, 9, 0, 10, 7, 11, 14, 8],
    [8, 15, 5, 3, 10, 0, 9, 6, 7, 12],
    [15, 8, 12, 4, 7, 9, 0, 13, 2, 11],
    [7, 2, 8, 6, 11, 6, 13, 0, 4, 3],
    [6, 10, 3, 8, 14, 7, 2, 4, 0, 15],
    [5, 9, 7, 5, 8, 12, 11, 3, 15, 0]
]

algorithme_genetique_rang(matrice_distances)
