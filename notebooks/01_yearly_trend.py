import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('../data/processed/placements_master.csv')

yearly = df.groupby('Year')['Total_Placed'].sum().sort_index()

plt.figure(figsize=(9, 5))
bars = plt.bar(yearly.index, yearly.values, color='#2563eb')
plt.title('Total Students Placed by Year', fontsize=14, fontweight='bold')
plt.xlabel('Batch Year')
plt.ylabel('Students Placed')
plt.xticks(rotation=30)
for b in bars:
    plt.text(b.get_x() + b.get_width()/2, b.get_height() + 5, int(b.get_height()),
              ha='center', fontsize=9)
plt.tight_layout()
plt.savefig('../charts/01_yearly_placements.png', dpi=150)
print("Saved 01_yearly_placements.png")
