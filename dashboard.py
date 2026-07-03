import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# LOAD DATA (TAB-SEPARATED FIX)
# -----------------------------
df = pd.read_csv("superstore.csv", sep="\t")

# Clean column names
df.columns = df.columns.str.strip()

print("\nCOLUMNS FOUND:")
print(df.columns.tolist())

# -----------------------------
# BASIC CHECK
# -----------------------------
print("\nFIRST 5 ROWS:")
print(df.head())

# -----------------------------
# HANDLE MISSING STANDARD COLUMNS SAFELY
# -----------------------------
# Rename columns if needed (adjusted for your dataset structure)
rename_map = {}

for col in df.columns:
    if "Order Date" in col:
        rename_map[col] = "Order Date"
    if "Sales" in col:
        rename_map[col] = "Sales"
    if "Profit" in col:
        rename_map[col] = "Profit"
    if "Region" in col:
        rename_map[col] = "Region"
    if "Product" in col:
        rename_map[col] = "Product Name"

df.rename(columns=rename_map, inplace=True)

# -----------------------------
# ONLY CONTINUE IF REQUIRED COLUMNS EXIST
# -----------------------------
required_cols = ["Order Date", "Sales"]

missing = [col for col in required_cols if col not in df.columns]

if missing:
    print("\n❌ Missing columns:", missing)
    print("Your dataset is different from expected Superstore format.")
    exit()

# -----------------------------
# DATA CLEANING
# -----------------------------
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")

# Convert numeric safely
if "Sales" in df.columns:
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")

if "Profit" in df.columns:
    df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")

# Drop empty rows
df.dropna(subset=["Order Date", "Sales"], inplace=True)

# -----------------------------
# KPI METRICS
# -----------------------------
print("\n===== KPI METRICS =====")
print("Total Sales:", df["Sales"].sum())

if "Profit" in df.columns:
    print("Total Profit:", df["Profit"].sum())

# -----------------------------
# VISUALIZATION SETUP
# -----------------------------
sns.set_style("whitegrid")
plt.figure(figsize=(14, 10))

# -----------------------------
# 1. SALES TREND
# -----------------------------
plt.subplot(2, 2, 1)

monthly_sales = df.groupby(df["Order Date"].dt.to_period("M"))["Sales"].sum()

plt.plot(monthly_sales.index.astype(str), monthly_sales.values, marker="o")
plt.title("Monthly Sales Trend")
plt.xticks(rotation=45)

# -----------------------------
# 2. REGION SALES (IF AVAILABLE)
# -----------------------------
plt.subplot(2, 2, 2)

if "Region" in df.columns:
    region_sales = df.groupby("Region")["Sales"].sum()
    sns.barplot(x=region_sales.index, y=region_sales.values)
    plt.title("Sales by Region")
else:
    plt.text(0.3, 0.5, "Region column not found", fontsize=12)

# -----------------------------
# 3. TOP PRODUCTS (IF AVAILABLE)
# -----------------------------
plt.subplot(2, 2, 3)

if "Product Name" in df.columns:
    top_products = df.groupby("Product Name")["Sales"].sum().nlargest(10)
    sns.barplot(x=top_products.values, y=top_products.index)
    plt.title("Top 10 Products")
else:
    plt.text(0.3, 0.5, "Product column not found", fontsize=12)

# -----------------------------
# 4. PROFIT DISTRIBUTION
# -----------------------------
plt.subplot(2, 2, 4)

if "Profit" in df.columns:
    sns.histplot(df["Profit"], bins=20, kde=True)
    plt.title("Profit Distribution")
else:
    plt.text(0.3, 0.5, "Profit column not found", fontsize=12)

# -----------------------------
# FINAL LAYOUT
# -----------------------------
plt.tight_layout()
plt.savefig("dashboard_output.png", dpi=300)
plt.show()

print("\n✅ Dashboard saved as dashboard_output.png")