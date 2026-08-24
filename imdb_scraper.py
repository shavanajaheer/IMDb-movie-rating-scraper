from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import re
import time
from datetime import datetime


driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)


url = "https://www.imdb.com/chart/top/"
driver.get(url)


time.sleep(10)


html = driver.page_source


movies = re.findall(r'"titleText":{"text":"(.*?)"', html)


years = re.findall(r'"releaseYear":{"year":(\d+)', html)


ratings = re.findall(r'"aggregateRating":([0-9.]+)', html)


movies = movies[:250]
years = years[:250]
ratings = ratings[:250]


df = pd.DataFrame({
    "Movie Name": movies,
    "Year": years,
    "Rating": ratings
})


print("\nIMDb Top 250 Movies\n")
print(df)


file_name = f"IMDb_Top_250_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
df.to_csv(file_name, index=False)

print(f"\nCSV File Saved Successfully: {file_name}")


driver.quit()