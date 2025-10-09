import csv
def read_actions(filename):
    actions=[]
    with open(filename, newline='',encoding='utf-8')as csvfile:
        reader=csv.DictReader(csvfile)
        for row in reader:
            name=row['name']
            try:
                price=float(row['price'])
                profit=float(row['profit'])
            except ValueError:
                continue
            if price > 0 and profit > 0:
                actions.append({'name':name,'price': price, 'profit': profit})
    return actions

def knapsack(actions,max_budget):
    #number of available actions
    n=len(actions)
    # work in cents to avoid floating point issues
    max_budget = int(max_budget * 100)
    #create two listes: one for prices(in cents), one for profits (in euros)
    prices = [int (a['price'] * 100) for a in actions]
    profits = [a['price'] * a['profit'] / 100 for a in actions]
    #create a list to store the best profits possible for each budget
    dp = [0] * (max_budget+1)
    #keep track of choices to reconstruct the selected action at the end
    keep=[[False] * (max_budget + 1) for _ in range(n)]
    # Loop through each action
    for i in range(n):
        # loop through each possible budget (from high to low)
        for w in range(max_budget,prices[i] - 1, -1):
            # if taking this actions gives a better profit, update dp and keep
            if dp[w - prices[i]] + profits[i] > dp[w]:
                dp[w] = dp[w - prices[i]] + profits[i]
                keep[i][w] = True # mark that we took this action for this budget
    # Reconstruct the list of selected actions by backtracking through 'keep' 
    w = max_budget
    selected = []
    for i in range(n - 1, -1, -1):
        if keep[i][w]:
            selected.append(actions[i])
            w -= prices[i]
    selected.reverse() # put actions back in original order
    # Return the list of selected actions and the total profit
    return selected, dp[max_budget]
def explore_dataset(actions):
    print(f"Nombre d'actions valides : {len(actions)}")
    prices = [a['price'] for a in actions]
    profits = [a['profit'] for a in actions]
    print(f"Prix moyen : {sum(prices)/len(prices):.2f}£")
    print(f"Profit moyen : {sum(profits)/len(profits):.2f}£")
    print(f"Prix min : {min(prices):.2f}£, Prix max : {max(prices):.2f}£")
    print(f"Profit min : {min(profits):.2f}%, Profit max : {max(profits):.2f}%")
def compare_with_sienna(selected,sienna_choices):
    algo_choices = set(a['name'] for a in selected)
    sienna_choices = set(sienna_choices)
    common = algo_choices & sienna_choices
    only_algo = algo_choices - sienna_choices
    only_sienna = sienna_choices - algo_choices
    print("\n Actions communes : ", sorted(common))
    print("\n Actions seulement dans l'algo : ",sorted(only_algo))
    print("\n Actions seulement chez Sienna : ",sorted(only_sienna))

#------Main------

#====For  DATA SET 1 =====
print("\n ==== DATASET 1 =====")
actions1 = read_actions('dataset1.csv')
explore_dataset(actions1)
budget = 500
selected1, total_profit1 = knapsack(actions1,budget)
total_cost1 = sum(a['price'] for a in selected1)
print("\nActions sélectionnées par l'algorithme :")
for a in selected1:
    print(f"{a['name']} - Prix : {a['price']}£, Profit : {a['profit']}%")
print(f"\nCoùt total : {total_cost1:.2f}£")
print(f"\n Profit total : {total_profit1:.2f}£")

#Sienna's choice for dataset 1
sienna1 = ['Share-GRUT']
sienna1_cost = 498.76
sienna1_profit = 196.61
print("\n Sienna a choisi: ",sienna1)
print(f"Coùt total Sienna : {sienna1_cost}£")
print(f"Profit total Sienna : {sienna1_profit}£")
compare_with_sienna(selected1, sienna1)
# === For DATASET 2 ===
print("\n=== DATASET 2 ===")
actions2 = read_actions('dataset2.csv')
explore_dataset(actions2)
selected2, total_profit2 = knapsack(actions2, budget)
total_cost2 = sum(a['price'] for a in selected2)
print("\nActions sélectionnées par l'algorithme :")
for a in selected2:
    print(f"{a['name']} - Prix : {a['price']}€, Profit : {a['profit']}%")
print(f"\nCoût total : {total_cost2:.2f}€")
print(f"Profit total : {total_profit2:.2f}€")

# Sienna's choices for dataset 2
sienna2 = [
    'Share-ECAQ', 'Share-IXCI', 'Share-FWBE', 'Share-ZOFA', 'Share-PLLK', 'Share-YFVZ', 'Share-ANFX', 'Share-PATS',
    'Share-NDKR', 'Share-ALIY', 'Share-JWGF', 'Share-JGTW', 'Share-FAPS', 'Share-VCAX', 'Share-LFXB', 'Share-DWSK',
    'Share-XQII', 'Share-ROOM'
]
sienna2_cost = 489.24
sienna2_profit = 193.78
print("\nSienna a choisi :", sienna2)
print(f"Coût total Sienna : {sienna2_cost}€")
print(f"Profit total Sienna : {sienna2_profit}€")
compare_with_sienna(selected2, sienna2)