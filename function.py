import json


def send_data():
    with open('data.json', 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data