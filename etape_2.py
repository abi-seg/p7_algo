import csv

# Function to read actions from the CSV file
def read_actions(filename):
    actions = []
    with open(filename, newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            name = row['Actions #']
            cost = float(row['Coût par action (en euros)'])
            profit_percent = float(row['Bénéfice (après 2 ans)'].replace('%', ''))
            profit = cost * (profit_percent / 100)
            # Only keep actions with positive cost and profit
            if cost > 0 and profit > 0:
                action = {}
                action['name'] = name
                action['cost'] = cost
                action['profit'] = profit
                actions.append(action)
    return actions

# Function to solve the knapsack problem using dynamic programming
def knapsack(actions, max_investment):
    n = len(actions)
    max_budget = int(max_investment * 100)  # Work in cents to avoid float issues

    # Create lists for costs and profits
    costs = []
    profits = []
    for action in actions:
        costs.append(int(action['cost'] * 100))  # Convert to cents
        profits.append(action['profit'])

    # Create the DP table
    dp = []
    for i in range(n + 1):
        row = []
        for w in range(max_budget + 1):
            row.append(0)
        dp.append(row)

    # Fill the DP table
    for i in range(1, n + 1):
        for w in range(max_budget + 1):
            if costs[i-1] <= w:
                without_action = dp[i-1][w]
                with_action = dp[i-1][w - costs[i-1]] + profits[i-1]
                dp[i][w] = max(without_action, with_action)
            else:
                dp[i][w] = dp[i-1][w]

    # Find the selected actions (backtracking)
    w = max_budget
    selected = []
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            selected.append(actions[i-1])
            w = w - costs[i-1]

    selected.reverse()  # To keep the original order

    # Calculate total cost and profit
    total_cost = 0
    total_profit = 0
    for action in selected:
        total_cost = total_cost + action['cost']
        total_profit = total_profit + action['profit']

    return selected, total_cost, total_profit

# Main program
if __name__ == "__main__":
    actions = read_actions('actions.csv')
    best_combination, total_cost, total_profit = knapsack(actions, 500)
    print("Best investment strategy:")
    for action in best_combination:
        print(action['name'], "- Cost:", action['cost'], "€", ", Profit:", round(action['profit'], 2), "€")
    print("\nTotal cost:", round(total_cost, 2), "€")
    print("Total profit after 2 years:", round(total_profit, 2), "€")