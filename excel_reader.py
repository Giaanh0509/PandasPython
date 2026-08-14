import pandas as pd

def read_excel(file_path):
    df = pd.read_excel(file_path)
    
    return df

if __name__ == "__main__":
    df = read_excel("employees.xls")
    print(df)

