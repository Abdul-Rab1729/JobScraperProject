from web_scraper import run_scrapper
from data_cleaner import clean_data
from eda_jobs import run_full_eda
from visualize_jobs import run_visulas

def main():
    run_scrapper()
    clean_data()
    run_full_eda()
    run_visulas()

if __name__ == "__main__":
    main()