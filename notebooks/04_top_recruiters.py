import pandas as pd
import matplotlib.pyplot as plt
import re

df = pd.read_csv('../data/processed/placements_master.csv')

# Normalize company names lightly so "TCS Ninja", "TCS Digital", "TCS Prime" etc.
# still roll up under a single group name for a fair "top recruiter" ranking.
def group_name(name):
    base = re.sub(r'\s*(Lev(el)?\s*\d+|L\d+|\(.*?\)|-\s*(SDE|SQA)|ASE|FSE)\s*$', '', name, flags=re.I).strip()
    return base if base else name

df['CompanyGroup'] = df['Company'].apply(group_name)

top_recruiters = (df.groupby('CompanyGroup')['Total_Placed']
                     .sum()
                     .sort_values(ascending=False)
                     .head(10))

plt.figure(figsize=(9, 6))
bars = plt.barh(top_recruiters.index[::-1], top_recruiters.values[::-1], color='#7c3aed')
plt.title('Top 10 Recruiters by Total Students Placed (2018-2026)', fontsize=13, fontweight='bold')
plt.xlabel('Total Students Placed (all years combined)')
for b in bars:
    plt.text(b.get_width() + 2, b.get_y() + b.get_height()/2, int(b.get_width()),
              va='center', fontsize=9)
plt.tight_layout()
plt.savefig('../charts/04_top_recruiters.png', dpi=150)
print("Saved 04_top_recruiters.png")
print(top_recruiters)
