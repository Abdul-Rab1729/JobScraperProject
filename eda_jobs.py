import pandas as pd

def load_data(csv_path):
    return pd.read_csv(csv_path) 

def basic_info(df):
    print(df.shape)
    print(df.columns)
    print(df.head())
    print(df.shape[0])

def unique_counts(df):    
    print(df["company_name"].nunique())
    print(df["location"].nunique())
    print(df['tag'].nunique())

def top_companies_locations(df):
    top_companies = df['company_name'].value_counts().head(10)
    print(top_companies)

    top_locations = df['location'].value_counts().head(10)
    print(top_locations)

def top_tags(df):
    all_tags = df['tag'].str.split(',')

    all_tags_flat = [tag.strip() for tags in all_tags for tag in tags]

    tag_counts = pd.Series(all_tags_flat).value_counts()
    print(tag_counts.head(10))

def run_full_eda(csv_path="jobs_cleaned.csv"):
    df = load_data(csv_path)
    basic_info(df)
    unique_counts(df)
    top_companies_locations(df)
    top_tags(df)

if __name__ == "__main__":
    run_full_eda()
