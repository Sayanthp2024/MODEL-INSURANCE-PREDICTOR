import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import warnings
warnings.filterwarnings('ignore')

# ── Load data ──────────────────────────────────────────────────────────────
df = pd.read_csv("c:/Users/sayxp/pavana/insurance_data.csv")
df.dropna(subset=['claim'], inplace=True)

# ── Color palette ─────────────────────────────────────────────────────────
PRIMARY   = '#6366f1'
SECONDARY = '#a855f7'
ACCENT    = '#ec4899'
BG        = '#0d0e15'
CARD      = '#1a1d2e'
TEXT      = '#e2e8f0'
GRID      = '#2a2d3e'

plt.style.use('dark_background')
plt.rcParams.update({
    'figure.facecolor': BG,
    'axes.facecolor': CARD,
    'axes.edgecolor': GRID,
    'axes.labelcolor': TEXT,
    'xtick.color': TEXT,
    'ytick.color': TEXT,
    'grid.color': GRID,
    'text.color': TEXT,
    'font.family': 'DejaVu Sans',
})

fig = plt.figure(figsize=(18, 14))
fig.patch.set_facecolor(BG)
gs = gridspec.GridSpec(3, 3, figure=fig, hspace=0.5, wspace=0.4)

# ── 1. Claim Distribution ─────────────────────────────────────────────────
ax1 = fig.add_subplot(gs[0, 0])
ax1.hist(df['claim'], bins=40, color=PRIMARY, alpha=0.85, edgecolor='none')
ax1.set_title('Claim Distribution', fontsize=12, fontweight='bold', pad=10)
ax1.set_xlabel('Claim Amount ($)')
ax1.set_ylabel('Count')
ax1.grid(axis='y', alpha=0.3)

# ── 2. Claim vs Age ────────────────────────────────────────────────────────
ax2 = fig.add_subplot(gs[0, 1])
ax2.scatter(df['age'], df['claim'], alpha=0.4, s=15, color=SECONDARY)
m, b = np.polyfit(df['age'].dropna(), df.loc[df['age'].notna(), 'claim'], 1)
x_line = np.linspace(df['age'].min(), df['age'].max(), 100)
ax2.plot(x_line, m * x_line + b, color=ACCENT, linewidth=2, label='Trend')
ax2.set_title('Claim vs Age', fontsize=12, fontweight='bold', pad=10)
ax2.set_xlabel('Age')
ax2.set_ylabel('Claim Amount ($)')
ax2.legend(fontsize=9)
ax2.grid(alpha=0.3)

# ── 3. Claim vs BMI ────────────────────────────────────────────────────────
ax3 = fig.add_subplot(gs[0, 2])
ax3.scatter(df['bmi'], df['claim'], alpha=0.4, s=15, color='#34d399')
m2, b2 = np.polyfit(df['bmi'].dropna(), df.loc[df['bmi'].notna(), 'claim'], 1)
x_bmi = np.linspace(df['bmi'].min(), df['bmi'].max(), 100)
ax3.plot(x_bmi, m2 * x_bmi + b2, color=ACCENT, linewidth=2, label='Trend')
ax3.set_title('Claim vs BMI', fontsize=12, fontweight='bold', pad=10)
ax3.set_xlabel('BMI')
ax3.set_ylabel('Claim Amount ($)')
ax3.legend(fontsize=9)
ax3.grid(alpha=0.3)

# ── 4. Avg Claim by Smoker ─────────────────────────────────────────────────
ax4 = fig.add_subplot(gs[1, 0])
smoker_avg = df.groupby('smoker')['claim'].mean()
bars = ax4.bar(smoker_avg.index, smoker_avg.values,
               color=[PRIMARY, ACCENT], edgecolor='none', width=0.5)
for bar, val in zip(bars, smoker_avg.values):
    ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 100,
             f'${val:,.0f}', ha='center', va='bottom', fontsize=9, color=TEXT)
ax4.set_title('Avg Claim: Smoker vs Non-Smoker', fontsize=12, fontweight='bold', pad=10)
ax4.set_ylabel('Avg Claim ($)')
ax4.grid(axis='y', alpha=0.3)

# ── 5. Avg Claim by Region ─────────────────────────────────────────────────
ax5 = fig.add_subplot(gs[1, 1])
region_avg = df.groupby('region')['claim'].mean().sort_values(ascending=False)
colors = [PRIMARY, SECONDARY, ACCENT, '#34d399']
bars5 = ax5.bar(region_avg.index, region_avg.values, color=colors, edgecolor='none', width=0.6)
for bar, val in zip(bars5, region_avg.values):
    ax5.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50,
             f'${val:,.0f}', ha='center', va='bottom', fontsize=8, color=TEXT)
ax5.set_title('Avg Claim by Region', fontsize=12, fontweight='bold', pad=10)
ax5.set_ylabel('Avg Claim ($)')
ax5.tick_params(axis='x', labelrotation=15)
ax5.grid(axis='y', alpha=0.3)

# ── 6. Avg Claim by Gender ─────────────────────────────────────────────────
ax6 = fig.add_subplot(gs[1, 2])
gender_avg = df.groupby('gender')['claim'].mean()
bars6 = ax6.bar(gender_avg.index, gender_avg.values,
                color=[PRIMARY, SECONDARY], edgecolor='none', width=0.5)
for bar, val in zip(bars6, gender_avg.values):
    ax6.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50,
             f'${val:,.0f}', ha='center', va='bottom', fontsize=9, color=TEXT)
ax6.set_title('Avg Claim by Gender', fontsize=12, fontweight='bold', pad=10)
ax6.set_ylabel('Avg Claim ($)')
ax6.grid(axis='y', alpha=0.3)

# ── 7. Claim vs Blood Pressure ────────────────────────────────────────────
ax7 = fig.add_subplot(gs[2, 0])
ax7.scatter(df['bloodpressure'], df['claim'], alpha=0.4, s=15, color='#fb923c')
ax7.set_title('Claim vs Blood Pressure', fontsize=12, fontweight='bold', pad=10)
ax7.set_xlabel('Blood Pressure')
ax7.set_ylabel('Claim Amount ($)')
ax7.grid(alpha=0.3)

# ── 8. Avg Claim by Number of Children ───────────────────────────────────
ax8 = fig.add_subplot(gs[2, 1])
children_avg = df.groupby('children')['claim'].mean()
ax8.plot(children_avg.index, children_avg.values,
         color=PRIMARY, marker='o', linewidth=2.5, markersize=8, markerfacecolor=ACCENT)
ax8.fill_between(children_avg.index, children_avg.values, alpha=0.15, color=PRIMARY)
ax8.set_title('Avg Claim by No. of Children', fontsize=12, fontweight='bold', pad=10)
ax8.set_xlabel('Number of Children')
ax8.set_ylabel('Avg Claim ($)')
ax8.grid(alpha=0.3)

# ── 9. Avg Claim: Diabetic vs Non-Diabetic ──────────────────────────────
ax9 = fig.add_subplot(gs[2, 2])
diab_avg = df.groupby('diabetic')['claim'].mean()
bars9 = ax9.bar(diab_avg.index, diab_avg.values,
                color=[PRIMARY, ACCENT], edgecolor='none', width=0.5)
for bar, val in zip(bars9, diab_avg.values):
    ax9.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50,
             f'${val:,.0f}', ha='center', va='bottom', fontsize=9, color=TEXT)
ax9.set_title('Avg Claim: Diabetic vs Non-Diabetic', fontsize=12, fontweight='bold', pad=10)
ax9.set_ylabel('Avg Claim ($)')
ax9.grid(axis='y', alpha=0.3)

# ── Suptitle ───────────────────────────────────────────────────────────────
fig.suptitle('Insurance Dataset — Relationship Analysis',
             fontsize=18, fontweight='bold', color=TEXT, y=1.01)

plt.savefig("c:/Users/sayxp/pavana/insurance_analysis.png",
            dpi=150, bbox_inches='tight', facecolor=BG)
print("✅ Plot saved to: c:/Users/sayxp/pavana/insurance_analysis.png")
plt.show()
