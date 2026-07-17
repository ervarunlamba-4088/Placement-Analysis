import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('../data/processed/placements_master.csv')

ctc_stats = df.groupby('Year')['CTC_Lakh'].agg(['mean', 'median', 'max']).sort_index()

fig, ax = plt.subplots(figsize=(10, 5.5))
ax.plot(ctc_stats.index, ctc_stats['mean'], marker='o', label='Average CTC', color='#2563eb', linewidth=2)
ax.plot(ctc_stats.index, ctc_stats['median'], marker='s', label='Median CTC', color='#059669', linewidth=2)
ax.bar(ctc_stats.index, ctc_stats['max'], alpha=0.15, color='#dc2626', label='Highest CTC (bar)')

ax.set_title('CTC Trend by Year (Rs. in Lakhs)', fontsize=14, fontweight='bold')
ax.set_xlabel('Batch Year')
ax.set_ylabel('CTC (Lakhs)')
plt.xticks(rotation=30)
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('../charts/03_ctc_trend.png', dpi=150)
print("Saved 03_ctc_trend.png")
print(ctc_stats)
