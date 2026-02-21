import requests
from bs4 import BeautifulSoup
import json

url = 'https://quotes.toscrape.com/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')
quotes = soup.find_all('div', class_='quote')

data = {}
for i, quote in enumerate(quotes, 1):
    text = quote.find('span', class_='text').text.strip()
    author = quote.find('small', class_='author').text.strip()
    author_link_elem = quote.find('a')
    author_link = 'https://quotes.toscrape.com' + author_link_elem['href']
    
    tags = {}
    tag_div = quote.find('div', class_='tags')
    if tag_div:
        for tag in tag_div.find_all('a', class_='tag'):
            tags[tag.text.strip()] = 'https://quotes.toscrape.com' + tag['href']
    
    data[str(i)] = {
        'text': text,
        'author': author,
        'link_author': author_link,
        'tags': tags
    }

with open('quotes.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f'Сохранено {len(data)} цитат')
