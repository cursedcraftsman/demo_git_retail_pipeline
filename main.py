from src.extract import extract_sales

def main():
    df = extract_sales("data/sales.csv")
    print(df)

if __name__ == "__main__":
    main()