from src.extract import extract_sales
from src.transform import clean_sales

def main():
    df = extract_sales("data/sales.csv")

    print("\nRaw Sales Data:")
    print(df)

    cleaned_df = clean_sales(df)

    print("\nCleaned Sales Data:")
    print(cleaned_df)

if __name__ == "__main__":
    main()