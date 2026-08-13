import pandas as pd

# ============================================================
# 1. ĐỌC FILE CSV
# ============================================================
df = pd.read_csv("employees.csv")

print("=== DATA ===")
print(df)

# ============================================================
# 2. XEM THÔNG TIN CƠ BẢN
# ============================================================
print("\n=== HEAD ===")
print(df.head())

print("\n=== TAIL ===")
print(df.tail())

print("\n=== SHAPE ===")
print(df.shape)

print("\n=== COLUMNS ===")
print(df.columns)

print("\n=== INFO ===")
df.info()

print("\n=== DESCRIBE ===")
print(df.describe())

# ============================================================
# 3. TRUY CẬP COLUMN / ROW
# ============================================================
print("\n=== NAME COLUMN ===")
print(df["name"])

print("\n=== NAME + SALARY ===")
print(df[["name", "salary"]])

print("\n=== ROW 0 ===")
print(df.iloc[0])

print("\n=== ROW 0-2 ===")
print(df.iloc[0:3])

# ============================================================
# 4. FILTER - LỌC DỮ LIỆU
# ============================================================
print("\n=== AGE >= 25 ===")
print(df[df["age"] >= 25])

print("\n=== DEPARTMENT == IT ===")
print(df[df["department"] == "IT"])

print("\n=== IT AND SALARY >= 3.2M ===")
print(df[(df["department"] == "IT") & (df["salary"] >= 3200000)])

print("\n=== TOKYO OR OSAKA ===")
print(df[df["city"].isin(["Tokyo", "Osaka"])])

# ============================================================
# 5. SORT - SẮP XẾP
# ============================================================
print("\n=== SORT BY SALARY ASC ===")
print(df.sort_values("salary"))

print("\n=== SORT BY SALARY DESC ===")
print(df.sort_values("salary", ascending=False))

print("\n=== SORT BY DEPARTMENT THEN SALARY ===")
print(df.sort_values(["department", "salary"], ascending=[True, False]))

# ============================================================
# 8. GROUPBY - CỰC KỲ QUAN TRỌNG
# ============================================================

print("\n===TOTAL SALARY BY DEPARTMENT ===")
print(df.groupby("department")["salary"].sum())

print("\n=== AVERAGE SALARY BY DEPARTMENT ===")
print(df.groupby("department")["salary"].mean())

print("\n=== EMPLOYEE COUNT BY DEPARTMENT ===")
print(df.groupby("department").size())

print("\n=== AVERAGE AGE + SALARY BY DEPARTMENT ===")
print(df.groupby("department")[["age", "salary"]].mean())
