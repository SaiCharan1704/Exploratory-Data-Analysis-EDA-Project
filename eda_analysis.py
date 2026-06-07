"""
╔══════════════════════════════════════════════════════════════╗
║         Exploratory Data Analysis (EDA) Project              ║
║         Analyze datasets to uncover patterns & trends        ║
╚══════════════════════════════════════════════════════════════╝
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings("ignore")

# ── Aesthetics Setup ──────────────────────────────────────────────────────────
plt.rcParams.update({
    "figure.facecolor": "#0d1117",
    "axes.facecolor":   "#161b22",
    "axes.edgecolor":   "#30363d",
    "axes.labelcolor":  "#c9d1d9",
    "xtick.color":      "#8b949e",
    "ytick.color":      "#8b949e",
    "text.color":       "#c9d1d9",
    "grid.color":       "#21262d",
    "grid.linestyle":   "--",
    "font.family":      "monospace",
})
ACCENT  = "#58a6ff"
ACCENT2 = "#3fb950"
ACCENT3 = "#f78166"

# ── 1. Generate Synthetic Dataset ─────────────────────────────────────────────
np.random.seed(42)
n = 600
df = pd.DataFrame({
    "Age":          np.random.randint(22, 65, n),
    "Income":       np.random.normal(55000, 18000, n).clip(15000, 130000),
    "Education_Yrs":np.random.randint(8, 22, n),
    "Experience":   np.random.randint(0, 40, n),
    "Satisfaction": np.random.choice([1,2,3,4,5], n, p=[0.05,0.10,0.25,0.35,0.25]),
    "Department":   np.random.choice(["Engineering","Marketing","HR","Finance","Sales"], n),
    "Churn":        np.random.choice([0, 1], n, p=[0.78, 0.22]),
})
df["Income"] += df["Education_Yrs"] * 1800 + df["Experience"] * 500

# ── 2. Statistical Summary ─────────────────────────────────────────────────────
print("=" * 60)
print("  EXPLORATORY DATA ANALYSIS REPORT")
print("=" * 60)
print(f"\n📊 Dataset Shape  : {df.shape[0]} rows × {df.shape[1]} columns")
print(f"🔍 Missing Values : {df.isnull().sum().sum()}")
print(f"🔢 Numeric Cols   : {df.select_dtypes(include=np.number).shape[1]}")
print(f"📝 Categorical    : {df.select_dtypes(include='object').shape[1]}")
print("\n── Statistical Summary ──────────────────────────────────")
print(df.describe().round(2).to_string())

# Correlation matrix
corr = df.select_dtypes(include=np.number).corr()
print("\n── Top Correlations (|r| > 0.3) ────────────────────────")
corr_pairs = (corr.where(np.triu(np.ones(corr.shape), k=1).astype(bool))
                  .stack().reset_index())
corr_pairs.columns = ["Feature A","Feature B","Correlation"]
top = corr_pairs[corr_pairs["Correlation"].abs() > 0.3].sort_values("Correlation",ascending=False)
print(top.to_string(index=False))

# ── 3. Visualizations ─────────────────────────────────────────────────────────

# — Figure 1: Overview Dashboard —
fig = plt.figure(figsize=(18, 12), facecolor="#0d1117")
fig.suptitle("Exploratory Data Analysis — Overview Dashboard",
             fontsize=18, color=ACCENT, fontweight="bold", y=0.98)
gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.45, wspace=0.35)

# Distribution: Income
ax1 = fig.add_subplot(gs[0, 0])
ax1.hist(df["Income"], bins=35, color=ACCENT, alpha=0.85, edgecolor="#0d1117")
ax1.set_title("Income Distribution", color=ACCENT, fontsize=11)
ax1.set_xlabel("Income ($)"); ax1.set_ylabel("Count")

# Distribution: Age
ax2 = fig.add_subplot(gs[0, 1])
ax2.hist(df["Age"], bins=25, color=ACCENT2, alpha=0.85, edgecolor="#0d1117")
ax2.set_title("Age Distribution", color=ACCENT2, fontsize=11)
ax2.set_xlabel("Age"); ax2.set_ylabel("Count")

# Department Counts
ax3 = fig.add_subplot(gs[0, 2])
dept_counts = df["Department"].value_counts()
colors = [ACCENT, ACCENT2, ACCENT3, "#d2a8ff", "#ffa657"]
ax3.barh(dept_counts.index, dept_counts.values, color=colors)
ax3.set_title("Dept. Distribution", color="#d2a8ff", fontsize=11)
ax3.set_xlabel("Count")

# Satisfaction Pie
ax4 = fig.add_subplot(gs[1, 0])
sat_counts = df["Satisfaction"].value_counts().sort_index()
wedge_colors = ["#f78166","#ffa657","#e3b341","#3fb950","#58a6ff"]
ax4.pie(sat_counts, labels=[f"⭐{i}" for i in sat_counts.index],
        colors=wedge_colors, autopct="%1.1f%%", textprops={"color":"#c9d1d9","fontsize":9})
ax4.set_title("Satisfaction Levels", color="#e3b341", fontsize=11)

# Churn Bar
ax5 = fig.add_subplot(gs[1, 1])
churn_counts = df["Churn"].value_counts()
ax5.bar(["Retained","Churned"], churn_counts.values,
        color=[ACCENT2, ACCENT3], width=0.5, edgecolor="#0d1117")
ax5.set_title("Churn Overview", color=ACCENT3, fontsize=11)
ax5.set_ylabel("Count")
for bar, val in zip(ax5.patches, churn_counts.values):
    ax5.text(bar.get_x()+bar.get_width()/2, bar.get_height()+5,
             str(val), ha="center", color="#c9d1d9", fontsize=10)

# Income vs Experience scatter
ax6 = fig.add_subplot(gs[1, 2])
sc = ax6.scatter(df["Experience"], df["Income"], c=df["Satisfaction"],
                 cmap="RdYlGn", alpha=0.55, s=18)
plt.colorbar(sc, ax=ax6, label="Satisfaction")
ax6.set_title("Income vs Experience", color=ACCENT, fontsize=11)
ax6.set_xlabel("Experience (yrs)"); ax6.set_ylabel("Income ($)")

plt.savefig("eda_overview_dashboard.png", dpi=150, bbox_inches="tight")
plt.close()

# — Figure 2: Correlation Heatmap —
fig2, ax = plt.subplots(figsize=(9, 7), facecolor="#0d1117")
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, mask=mask, ax=ax, annot=True, fmt=".2f", cmap="coolwarm",
            linewidths=0.5, linecolor="#0d1117",
            annot_kws={"size": 10, "color": "white"},
            cbar_kws={"shrink": 0.8})
ax.set_title("Feature Correlation Heatmap", fontsize=14, color=ACCENT,
             fontweight="bold", pad=15)
ax.tick_params(colors="#8b949e")
plt.tight_layout()
plt.savefig("eda_correlation_heatmap.png", dpi=150, bbox_inches="tight")
plt.close()

# — Figure 3: Income by Department (Box plots) —
fig3, ax = plt.subplots(figsize=(12, 6), facecolor="#0d1117")
dept_order = df.groupby("Department")["Income"].median().sort_values(ascending=False).index
data_by_dept = [df[df["Department"]==d]["Income"].values for d in dept_order]
bp = ax.boxplot(data_by_dept, patch_artist=True, notch=True,
                medianprops=dict(color="#ffa657", linewidth=2))
for patch, color in zip(bp["boxes"], colors):
    patch.set_facecolor(color); patch.set_alpha(0.7)
ax.set_xticklabels(dept_order, color="#c9d1d9")
ax.set_title("Income Distribution by Department", fontsize=14,
             color=ACCENT, fontweight="bold")
ax.set_ylabel("Income ($)")
ax.yaxis.grid(True)
plt.tight_layout()
plt.savefig("eda_income_by_dept.png", dpi=150, bbox_inches="tight")
plt.close()

print("\n✅ Plots saved:")
print("   • eda_overview_dashboard.png")
print("   • eda_correlation_heatmap.png")
print("   • eda_income_by_dept.png")
