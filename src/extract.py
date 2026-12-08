import pandas as pd

#This function reads the CSV file and returns a pandas DataFrame.

def extract_sales(file_path):
    df = pd.read_csv(file_path)
    print("Data extracted successfully!")
    return df