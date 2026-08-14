import pandas as pd

df = pd.read_excel("employees.xls")

df["name"] = df["name"].str.upper()

def classify_age(age):
    if age < 23:
        return "Young"
    elif age <= 26:
        return "Middle"
    else:
        return "Senior"

department_summary = df.groupby("department").agg(
    employee_count=("id", "count"),
).reset_index()

city_summary = df.groupby("city").agg(
    employee_count=("id", "count"),
    avg_salary=("salary", "mean")
).reset_index()