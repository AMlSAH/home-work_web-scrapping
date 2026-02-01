import requests
from bs4 import BeautifulSoup

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

URL = 'https://habr.com/ru/articles/'
HEADERS = {
    'User-Agent': 'Mozilla/5.0'
}

def contains_keywords(text, keywords):
    text = text.lower()
    return any(keyword.lower() in text for keyword in keywords)

response = requests.get(URL, headers=HEADERS)
response.raise_for_status()

soup = BeautifulSoup(response.text, 'html.parser')

articles = soup.find_all('article')

for article in articles:
    title_tag = article.find('h2')
    if not title_tag:
        continue

    title = title_tag.text.strip()
    link = 'https://habr.com' + title_tag.find('a')['href']

    preview_tag = article.find('div', class_='article-formatted-body')
    preview_text = preview_tag.text.strip() if preview_tag else ''

    date_tag = article.find('time')
    date = date_tag['title'] if date_tag else 'Без даты'

    full_text = f"{title} {preview_text}"

    if contains_keywords(full_text, KEYWORDS):
        print(f"{date} – {title} – {link}")
