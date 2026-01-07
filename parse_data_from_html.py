from bs4 import BeautifulSoup
import json

def get_property_data_from_html(html_content):
    soup = BeautifulSoup(html_content, 'html.parser')
    next_data_script = soup.find('script', {'id': '__NEXT_DATA__', 'type': 'application/json'})
    next_data_json = next_data_script.getText()
    next_data_dict = json.loads(next_data_json)
    r = json.loads(next_data_dict['props']['pageProps']['componentProps']['gdpClientCache'])
    found_key = next((k for k in r if k.startswith('ForSale') or k.startswith('ForRent')), None)
    if not found_key:
        raise KeyError("No key starting with 'ForSale' or 'ForRent' found in gdpClientCache")
    data = r[found_key]['property']
    return data

# with open('sell.html', 'r', encoding='utf-8') as f:
#     html_content = f.read()

# print(get_property_data_from_html(html_content))