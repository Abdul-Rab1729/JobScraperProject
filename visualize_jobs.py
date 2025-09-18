import pandas as pd
import matplotlib.pyplot as plt

def run_visulas():
    df = pd.read_csv("jobs_cleaned.csv")

    def plot_top_companies():
        top_companies = df['company_name'].value_counts().head(10)

        plt.figure(figsize=(10,6))
        top_companies.plot(kind="bar", color="skyblue", edgecolor="black")

        plt.title("Top 10 Hiring Companies", fontsize=16)
        plt.xlabel("Company",fontsize=12)
        plt.ylabel("Number of Jobs", fontsize=12)
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()

        plt.savefig("plots/top_companies.png")
        plt.show()

    def plot_job_tags():
        all_tags = df['tag'].str.split(',')

        all_tags_flat = [tag.strip() for tags in all_tags for tag in tags]

        tag_counts = pd.Series(all_tags_flat).value_counts()

        top_tags = tag_counts.head(10)

        plt.figure(figsize=(10,5))
        top_tags.plot(kind = "pie")
        plt.title("Top 10 tags")

        plt.savefig("plots/jab_tags_pie.png")
        plt.show()

    def plot_top_locations():
        top_locations = df['location'].value_counts().head(10)
        
        plt.figure(figsize=(10,5))
        top_locations.plot(kind="bar",color="skyblue",edgecolor="black")
        plt.title("Top 10 Locations",fontsize=16)
        plt.xlabel("Locations",fontsize=12)
        plt.ylabel("Number of Jobs",fontsize=12)
        plt.xticks(rotation=45,ha="right")
        plt.tight_layout()

        plt.savefig("plots/top_locations.png")
        plt.show()

    
    plot_top_companies()
    plot_job_tags()
    plot_top_locations()