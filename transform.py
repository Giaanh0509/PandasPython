import pandas as pd

def transform_employees(df):
    
    df["name"] = df["name"].str.upper()
    
    return df

if __name__ == "__main__":
    df = pd.read_excel("employees.xls")
    df = transform_employees(df)
    print(df)