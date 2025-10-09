import csv
from itertools import combinations
# charger les données
actions = []
with open('actions.csv', newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    print(reader.fieldnames)
    for row in reader:
        name = row['Actions #']
        cost = float(row['Coût par action (en euros)'])
        #retirer le % et convertir en float
        profit_percent = float(row['Bénéfice (après 2 ans)'].replace('%',''))
        profit = cost * (profit_percent/100)
        actions.append({'name': name, 'cost' : cost, 'profit': profit})
#Initialiation
max_investment = 500
best_profit = 0
best_combination = []
# Explorer toutes les combinaisons possibles
for r in range(1, len(actions) + 1):
    #Get all combinations of r actions
    for combo in combinations(actions, r):
        total_cost = 0
        total_profit = 0
        #calculate total cost and profit for this combination
        for action in combo:
            total_cost = total_cost + action['cost']
            total_profit = total_profit + action['profit']
        #check if this combination is better and within the budget
        if total_cost <= max_investment:
            # Print every valid combination
            #print([a['name'] for a in combo], "-> coût:", total_cost, "profit:", total_profit)
            if total_profit > best_profit:
                best_profit = total_profit
                best_combination = combo
# Afficher le résultat
print("Meilleure combinaison d'actions :")
for action in best_combination:
    print(f"{action['name']} - Coût : {action['cost']}€, Profit : {action['profit']:.2f}€")
print(f"\nCoût total : {sum(a['cost'] for a in best_combination)}€")
print(f"Profit total après 2 ans : {best_profit:.2f}€")
