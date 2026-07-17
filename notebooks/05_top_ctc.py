import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('../data/processed/placements_master.csv')

top_ctc = df.sort_values('CTC_Lakh', ascending=False).drop_duplicates('Company').head(10)
top_ctc = top_ctc.sort_values('CTC_Lakh')

plt.figure(figsize=(9, 6))
labels = top_ctc['Company'] + ' (' + top_ctc['Year'] + ')'
bars = plt.barh(labels, top_ctc['CTC_Lakh'], color='#dc2626')
plt.title('Top 10 Highest CTC Offers (2018-2026)', fontsize=13, fontweight='bold')
plt.xlabel('CTC (Rs. in Lakhs)')
for b in bars:
    plt.text(b.get_width() + 1, b.get_y() + b.get_height()/2, f"{b.get_width():.1f}L",
              va='center', fontsize=9)
plt.tight_layout()
plt.savefig('../charts/05_top_ctc_offers.png', dpi=150)
print("Saved 05_top_ctc_offers.png")
print(top_ctc[['Year', 'Company', 'CTC_Lakh']])
