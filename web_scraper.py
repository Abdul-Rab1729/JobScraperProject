import requests
import pandas as pd
from bs4 import BeautifulSoup
def run_scrapper(output_csv="jobs.csv"):
    url = "https://weworkremotely.com/remote-jobs"
    response = requests.get(url)
    html_content = response.text

    soup = BeautifulSoup(html_content, 'html.parser')

    job_cards = soup.find_all("li" , class_= "new-listing-container")

    dict ={
        "job_title":[],
        "company_name":[],
        "location":[],
        "tag":[],
        "job_link":[]
    }
    #print(job_cards[0].prettify())
    for job_card in job_cards:
        title_tag = job_card.find("h3", class_="new-listing__header__title")
        title = title_tag.text.strip() if title_tag else None
        dict["job_title"].append(title)
        dict["company_name"].append(job_card.find("p", class_="new-listing__company-name").text.strip())
        location_tag = job_card.find("p", class_="new-listing__company-headquarters")
        if location_tag:
            dict["location"].append(location_tag.text.strip())
        else:
            dict["location"].append("")

        tag_class = job_card.find("div", class_="new-listing__categories")
        if tag_class:
            tags = [p.text.strip() for p in tag_class.find_all("p")]
            dict["tag"].append(", ".join(tags))
        else:
            dict["tag"].append("")
        link = job_card.find("a")["href"]
        full_link = "https://weworkremotely.com" + link
        dict["job_link"].append(full_link)

    df = pd.DataFrame(dict)
    #print(df)
    df.to_csv(output_csv,index=False, encoding="utf-8")
    print(f"Scraped {len(df)} jobs and saved to {output_csv}")