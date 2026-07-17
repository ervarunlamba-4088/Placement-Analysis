import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('../data/processed/placements_master.csv')

branch_yearly = df.groupby('Year')[['Comp', 'ETC', 'IT', 'Mech']].sum().sort_index()

plt.figure(figsize=(10, 5.5))
for col, color in zip(['Comp', 'ETC', 'IT', 'Mech'], ['#2563eb', '#059669', '#d97706', '#dc2626']):
    plt.plot(branch_yearly.index, branch_yearly[col], marker='o', label=col, color=color, linewidth=2)

plt.title('Branch-wise Placements Over the Years', fontsize=14, fontweight='bold')
plt.xlabel('Batch Year')
plt.ylabel('Students Placed')
plt.xticks(rotation=30)
plt.legend(title='Branch')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('../charts/02_branch_trend.png', dpi=150)
print("Saved 02_branch_trend.png")
