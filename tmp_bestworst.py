import pandas as pd
df = pd.read_csv('insurance_data.csv')
best_case = df[df['claim'] == df['claim'].min()].iloc[0]
worst_case = df[df['claim'] == df['claim'].max()].iloc[0]

with open('output.txt', 'w') as f:
    f.write("--- Best Case (Lowest Claim) ---\n")
    for key, value in best_case.items():
        f.write(f"{key}: {value}\n")
    f.write("\n--- Worst Case (Highest Claim) ---\n")
    for key, value in worst_case.items():
        f.write(f"{key}: {value}\n")
