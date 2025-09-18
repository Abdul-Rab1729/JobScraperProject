import pandas as pd
import os

def clean_data(input_file="jobs.csv", output_file="jobs_cleaned.csv"):
    if not os.path.exists(input_file):
        print(f"Input file {input_file} not found. Please run the scraper first.")
        return

    df = pd.read_csv(input_file)

    df=df.fillna("Not specified")
    print(df.isnull().sum())
    df=df.drop_duplicates()
    print(df.duplicated().sum())

    def fix_link(link):
        if link.startswith("https://weworkremotely.comhttps://"):
            return link.replace("https://weworkremotely.com", "", 1)
        return link

    df["job_link"] = df["job_link"].apply(fix_link)

    df.to_csv(output_file, index=False)
    print(f"Cleaned data saved to {output_file}")