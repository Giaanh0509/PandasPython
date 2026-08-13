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
# 6. TẠO COLUMN MỚI
# ============================================================
df["salary_million"] = df["salary"] / 1_000_000

df["is_high_salary"] = df["salary"] >= 3_500_000

print("\n=== NEW COLUMNS ===")
print(df[["name", "salary", "salary_million", "is_high_salary"]])

# ============================================================
# 7. THAY ĐỔI DỮ LIỆU
# ============================================================
df_copy = df.copy()

df_copy.loc[df_copy["age"] >= 25, "age_group"] = "25+"
df_copy.loc[df_copy["age"] < 25, "age_group"] = "Under 25"

print("\n=== AGE GROUP ===")
print(df_copy[["name", "age", "age_group"]])

# ============================================================
# 8. GROUPBY - CỰC KỲ QUAN TRỌNG
# ============================================================
print("\n=== AVERAGE SALARY BY DEPARTMENT ===")
print(df.groupby("department")["salary"].mean())

print("\n=== EMPLOYEE COUNT BY DEPARTMENT ===")
print(df.groupby("department").size())

print("\n=== AVERAGE AGE + SALARY BY DEPARTMENT ===")
print(df.groupby("department")[["age", "salary"]].mean())

# ============================================================
# 9. AGGREGATION
# ============================================================
print("\n=== AGGREGATION ===")
result = df.groupby("department").agg(
    employee_count=("id", "count"),
    average_salary=("salary", "mean"),
    max_salary=("salary", "max"),
    min_salary=("salary", "min"),
)

print(result)

# ============================================================
# 10. XỬ LÝ MISSING VALUE
# ============================================================
print("\n=== MISSING VALUES ===")
print(df.isnull().sum())

# Ví dụ:
# df["salary"] = df["salary"].fillna(0)
# df = df.dropna()

# ============================================================
# 11. VALUE_COUNTS
# ============================================================
print("\n=== CITY COUNTS ===")
print(df["city"].value_counts())

print("\n=== DEPARTMENT COUNTS ===")
print(df["department"].value_counts())

# ============================================================
# 12. APPLY
# ============================================================
df["salary_after_tax"] = df["salary"].apply(lambda x: x * 0.9)

print("\n=== SALARY AFTER TAX ===")
print(df[["name", "salary", "salary_after_tax"]])

# ============================================================
# 13. QUERY - CÁCH FILTER GỌN HƠN
# ============================================================
print("\n=== QUERY ===")
print(df.query("age >= 25 and salary >= 3200000"))

# ============================================================
# 14. DROP / RENAME
# ============================================================
temp = df.copy()

temp = temp.rename(columns={"name": "employee_name"})
temp = temp.drop(columns=["is_high_salary"])

print("\n=== RENAME + DROP ===")
print(temp.head())

# ============================================================
# 15. XUẤT KẾT QUẢ RA CSV
# ============================================================
result.to_csv("department_summary.csv", encoding="utf-8-sig")

print("\nĐã tạo file department_summary.csv")
