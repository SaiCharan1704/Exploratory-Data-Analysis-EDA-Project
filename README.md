# Exploratory-Data-Analysis-EDA-Project
<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=30&duration=3000&pause=1000&color=58A6FF&center=true&vCenter=true&width=700&lines=Exploratory+Data+Analysis+Project;Uncovering+Patterns+%26+Trends;Statistical+Insights+%7C+Visual+Reports" alt="Typing SVG" />

<br/>

<img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/Pandas-2.0+-150458?style=for-the-badge&logo=pandas&logoColor=white"/>
<img src="https://img.shields.io/badge/Seaborn-0.12+-4EABE8?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/Matplotlib-3.7+-11557C?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/SciPy-1.11+-8CAAE6?style=for-the-badge&logo=scipy&logoColor=white"/>

<br/><br/>

<img src="https://img.shields.io/badge/Status-Active-3fb950?style=flat-square"/>
<img src="https://img.shields.io/badge/License-MIT-f78166?style=flat-square"/>
<img src="https://img.shields.io/badge/Type-Data%20Science%20Project-58a6ff?style=flat-square"/>
<img src="https://img.shields.io/badge/Level-Beginner%20Friendly-ffa657?style=flat-square"/>

</div>

---

## 📖 About The Project

> **Analyze a dataset to uncover hidden patterns, trends, and relationships** using statistical summaries and powerful visualizations — presented in a clean, structured report.

This project walks through a complete EDA pipeline: from raw data ingestion and statistical profiling to correlation analysis, distribution plots, and department-level comparisons — all rendered in a dark-themed, publication-ready visual dashboard.

---

## ✨ Key Features

<table>
<tr>
<td width="33%" align="center">

### 📊 Statistical Summaries
Full descriptive statistics — mean, std, quartiles, skewness — across all numeric features with missing value diagnostics.

</td>
<td width="33%" align="center">

### 🔗 Correlation Analysis
Heatmap of feature correlations to identify key influencing factors and multicollinearity between variables.

</td>
<td width="33%" align="center">

### 📈 Visual Insights
Multi-panel dashboard covering distributions, pie charts, scatter plots, and box plots — saved as high-DPI PNGs.

</td>
</tr>
</table>

---

## 🗂️ Project Structure

```
📦 eda-project/
├── 📄 eda_analysis.py               ← Main EDA pipeline script
├── 📋 requirements.txt              ← Python dependencies
├── 📊 eda_overview_dashboard.png    ← Generated: 6-panel overview chart
├── 🔥 eda_correlation_heatmap.png   ← Generated: Feature correlation heatmap
├── 📦 eda_income_by_dept.png        ← Generated: Box plots by department
└── 📘 README.md                     ← You are here
```

---

## 📊 Generated Visualizations

| Plot | Description |
|------|-------------|
| `eda_overview_dashboard.png` | 6-panel grid: Income distribution, Age histogram, Dept breakdown, Satisfaction pie, Churn bar, Income vs Experience scatter |
| `eda_correlation_heatmap.png` | Lower-triangle Pearson correlation matrix with annotated r-values |
| `eda_income_by_dept.png` | Notched box plots comparing salary distributions across all departments |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- pip package manager

### Installation & Run

```bash
# 1️⃣  Clone the repository
git clone https://github.com/<your-username>/eda-project.git
cd eda-project

# 2️⃣  Install dependencies
pip install -r requirements.txt

# 3️⃣  Run the EDA pipeline
python eda_analysis.py
```

---

## 📋 Dataset Overview

The script generates a **synthetic employee dataset** (600 rows × 7 columns) for demonstration:

| Column | Type | Description |
|--------|------|-------------|
| `Age` | Integer | Employee age (22–65) |
| `Income` | Float | Annual salary in USD |
| `Education_Yrs` | Integer | Years of formal education |
| `Experience` | Integer | Work experience in years |
| `Satisfaction` | Integer | Job satisfaction score (1–5) |
| `Department` | String | Business unit (5 categories) |
| `Churn` | Binary | Whether employee left (0 = No, 1 = Yes) |

> 💡 **Tip:** Swap in your own CSV by replacing the data generation block with `pd.read_csv("your_data.csv")`

---

## 📈 Sample Output (Console)

```
============================================================
  EXPLORATORY DATA ANALYSIS REPORT
============================================================

📊 Dataset Shape  : 600 rows × 7 columns
🔍 Missing Values : 0
🔢 Numeric Cols   : 6
📝 Categorical    : 1

── Statistical Summary ────────────────────────────────────
             Age      Income  Education_Yrs  ...
count   600.000     600.000        600.000
mean     43.412   72841.230         14.920
std      12.433   22103.441          4.027
min      22.000   15000.000          8.000
...

── Top Correlations (|r| > 0.3) ──────────────────────────
 Feature A    Feature B    Correlation
    Income  Education_Yrs         0.71
    Income    Experience          0.58
       Age    Experience          0.47

✅ Plots saved:
   • eda_overview_dashboard.png
   • eda_correlation_heatmap.png
   • eda_income_by_dept.png
```

---

## 🛠️ Technologies Used

| Tool | Purpose |
|------|---------|
| ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white) | Data loading, cleaning & manipulation |
| ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat&logo=numpy&logoColor=white) | Numerical operations & synthetic data generation |
| ![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat&logo=python&logoColor=white) | Core plotting & multi-panel dashboards |
| ![Seaborn](https://img.shields.io/badge/Seaborn-4EABE8?style=flat&logo=python&logoColor=white) | Statistical heatmaps & styled charts |
| ![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=flat&logo=scipy&logoColor=white) | Statistical computations |

---

## 🎯 Expected Outcomes

By completing this project, you will:

- ✅ Understand how to **profile** a dataset (shape, types, nulls, statistics)
- ✅ Identify **correlations** and multicollinear features
- ✅ Communicate insights through **publication-quality plots**
- ✅ Build a reusable **EDA template** for future datasets
- ✅ Develop **analytical thinking** and data exploration skills

---

## 📄 License

Distributed under the **MIT License** — free to use, modify, and distribute.

---

<div align="center">

**⭐ Star this repo if it helped you!**

Made with 💙 for data enthusiasts

</div>
