import random
import requests
import cloudscraper
import bs4
import re
import pandas as pd
from datetime import datetime, timedelta
import yfinance as yf
import time

scraper = cloudscraper.create_scraper()

cookies = [
  {
    "name": "SOCS",
    "value": "CAISHAgCEhJnd3NfMjAyNTAzMTEtMF9SQzIaAmVuIAEaBgiAhtO-Bg"
  },
  {
    "name": "SEARCH_SAMESITE",
    "value": "CgQI8J4B"
  },
  {
    "name": "SID",
    "value": "g.a0001QgVHAHvqupM5aVmkbPZCt0X0fn7urIqVWFaE89xn2U4L4kkGRn2okaSg2JxWX8dQQEljwACgYKAeoSARcSFQHGX2MiRTihDtHJG5CZZSaB8asHhBoVAUF8yKqQWxhuXGYlH8gyLb6NkxTS0076"
  },
  {
    "name": "APISID",
    "value": "4uPT3OB-yqShLLVa/Ae8wVXHNxgQN5Six0"
  },
  {
    "name": "SAPISID",
    "value": "u067rb2UUjdVbEMt/A3U_8X2UhYkodHra2"
  },
  {
    "name": "__Secure-1PAPISID",
    "value": "u067rb2UUjdVbEMt/A3U_8X2UhYkodHra2"
  },
  {
    "name": "__Secure-3PAPISID",
    "value": "u067rb2UUjdVbEMt/A3U_8X2UhYkodHra2"
  },
  {
    "name": "UULE",
    "value": "a+cm9sZTogMQpwcm9kdWNlcjogMTIKdGltZXN0YW1wOiAxNzU4NTQ1MTMyODQ3MDAwCmxhdGxuZyB7CiAgbGF0aXR1ZGVfZTc6IDUxNTA3MjE3OAogIGxvbmdpdHVkZV9lNzogLTEyNzU4NjIKfQpyYWRpdXM6IDEwOTM4MDg1LjUwMjE1NDYyNgpwcm92ZW5hbmNlOiA2Cg=="
  },
  {
    "name": "DV",
    "value": "s_cendcriJJnACJ-bZgLX56NDII3l5lw4P5MyRCtQwAAABAAv-0_JZM9NAAAABhFrO4c0K_MJAAAAIg4XiIVaGUaDgAAgMnV5ChspL1vBAAAAA"
  },
  {
    "name": "SIDCC",
    "value": "AKEyXzUJUCwewsA7mMUihEldScGmNobd5zG4WYYHl1dm_TM8dbsDGrvrTL8t5sP99kfRe3ugzbI"
  }
]

for i in cookies:
	scraper.cookies.set(i["name"],i["value"])

f = open("news.txt", "a")

start_day = 0
days = 300
for i in range(start_day, days):
	date = datetime.now() - timedelta(days=i)
	date_str = date.strftime("%Y-%m-%d")
	tommorrow_str = (date + timedelta(days=1)).strftime("%Y-%m-%d")

	f.write(date_str +"\n")

	scraper.get("https://www.google.com/search?q=news+bbc+after%3A" + date_str + "+before%3A" + tommorrow_str)

	# Fetch Google results page and parse
	google_html = scraper.get("https://www.google.com/search?q=news+bbc+after%3A" + date_str + "+before%3A" + tommorrow_str).text
	with open("google_html.txt", "w", encoding="utf-8") as f:
		f.write(google_html)
	soup = bs4.BeautifulSoup(google_html, "html.parser")
	# Find cite elements that include https://bbc.co.uk (case-insensitive), then the parent <a>, then its <h3> text
	for cite_tag in soup.find_all("cite", string=re.compile(r"bbc", re.IGNORECASE)):
		parent_link = cite_tag.find_parent("a")
		if not parent_link:
			print("No parent link found")
			continue
		h3 = parent_link.find("h3")
		if not h3:
			print("No h3 found")
			continue
		text_content = h3.get_text(strip=True)
		if text_content:
			f.write("\t"+ text_content + "\n")
		else:
			print("No text content found")
	time.sleep(random.randint(10, 30))
	if i % 10 == 0:
		print(f"Processed {i} days")
		f.flush()
f.close()

