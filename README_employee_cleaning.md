# Employee Data Cleaning — Python Data Wrangling Project

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Cleaning-green)
![NumPy](https://img.shields.io/badge/NumPy-Numerical-orange)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

---

## 📌 Project Overview

A practical data cleaning project on a real-world employee dataset demonstrating essential data wrangling techniques. Covers the most common data quality issues faced by data analysts — missing values, incorrect data, duplicates, and wrong data types — and applies the correct fix for each scenario.

This is one of the most important foundational skills in data analytics. Clean data = reliable insights.

---

## 📁 Files

| File | Description |
|---|---|
| `tempor12.py` | Main data cleaning script |
| `employees.csv` | Raw dataset with intentional quality issues |
| `emp_cleaned.csv` | Output — clean dataset (auto-generated) |

---

## 🔧 Tools & Libraries

`Python` · `Pandas` · `NumPy`

---

## 🚀 How to Run

```bash
# Install dependencies
pip install pandas numpy

# Run the script
python tempor12.py
```

---

## 🔍 What the Script Does

### 1. Load Data
```python
data = pd.read_csv("employees.csv")
```
- Loads the raw employee dataset
- Inspects shape, data types, and summary statistics

---

### 2. Handle Missing Values

**Three strategies used — chosen based on data type and context:**

```python
# Strategy 1 — Fill with a fixed label (for categorical text)
data["Gender"].fillna("unknown", inplace=True)

# Strategy 2 — Fill with median (for numeric with outliers)
med = data["Salary"].median()
data["Salary"].fillna(med, inplace=True)

# Strategy 3 — Fill with mode (for binary/categorical columns)
mod = data["Senior Management"].mode()[0]
data["Senior Management"].fillna(mod, inplace=True)
```

**Why these choices matter:**
| Column | Strategy | Reason |
|---|---|---|
| Gender | Fixed label "unknown" | Can't assume gender — label honestly |
| Salary | Median | Salary has outliers — median is more robust than mean |
| Senior Management | Mode | Binary column — most frequent value is safest assumption |

---

### 3. Fix Incorrect Data

```python
# Any salary below 10,000 is considered incorrect — replace with median
for i in data.index:
    if data.loc[i, "Salary"] < 10000:
        data.loc[i, "Salary"] = med
```

- Identifies and corrects outlier/incorrect values using business logic
- Row-level conditional validation

---

### 4. Remove Duplicates

```python
data.drop_duplicates(inplace=True)
```

- Detects and removes exact duplicate rows
- Verifies record count before and after

---

### 5. Fix Wrong Data Types

```python
# Convert date strings to proper datetime format
data["Start Date"] = pd.to_datetime(data["Start Date"], errors="coerce")
```

- Converts string date column to `datetime64` for proper date operations
- Uses `errors="coerce"` to handle unparseable dates gracefully (sets to NaT instead of crashing)

---

### 6. DataFrame Operations (Bonus)

Also demonstrates `loc` and `iloc` for precise data selection:

```python
# Select even rows using iloc
df.iloc[1::2, :]

# Select odd columns (name, qualify)
df.iloc[:, [0, 2]]

# Combine — even rows AND odd columns
df.iloc[1::2, [0, 2]]
```

---

## 💡 Key Concepts Demonstrated

| Concept | Method Used |
|---|---|
| Missing value handling | `fillna()` with mean/median/mode/label |
| Outlier correction | Conditional `for` loop with `loc` |
| Duplicate removal | `drop_duplicates()` |
| Data type correction | `pd.to_datetime()` with `errors='coerce'` |
| Row/column selection | `loc` and `iloc` |
| Descriptive statistics | `describe()`, `info()` |

---

## 📊 When to Use Mean vs Median vs Mode

This project applies the correct imputation strategy for each column type:

```
Mean   → Numerical data with NO outliers
Median → Numerical data WITH outliers (e.g. Salary, Age, Price)
Mode   → Categorical or binary columns (e.g. Gender, Yes/No fields)
```

---

## 👩‍💻 Author

**Navya Sri Murari** | navyasrimurari8@gmail.com | Hyderabad, India
🔗 [Tableau Public Portfolio](https://public.tableau.com/app/profile/navya.murari/vizzes)
📍 Open to Data Analyst roles — Hyderabad & Remote
