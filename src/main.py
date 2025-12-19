import pandas as pd
import requests, json, openai

# URL da API publica como experimento
url_api = 'https://jsonplaceholder.typicode.com/users'

df = pd.read_csv('data\SDW2023.csv')
user_ids = df['UserID'].tolist()
print(user_ids)

def get_user(id):
    response = requests.get(f"{url_api}/{id}")
    return response.json() if response.status_code == 200 else None


users = []

for id in user_ids:
    user = get_user(id)
    if user is not None:
        users.append(user)

print(json.dumps(users, indent= 2))

# Insira sua chave da OpenIa entre aspas na variavel "key_chat_gpt"
key_chat_gpt = ''

openai.api_key = key_chat_gpt

def generate_ai_news(user):
    completion = openai.ChatCompletion.create(
        model="gpt-4",
        messages = [
        {
            "role": "system",
            "content": "Você é um especialista em vendas de imóveis."
        },
        {
            "role": "user",
            "content": f"Crie uma mensagem para {user['name']} passando uma prosposta de imóvel ficticio (máximo de 100 caracteres, pode ser em qualquer região do país)"
        }
        ])
    return completion.choices[0].message.content.strip('\"')

for user in users:
    news = generate_ai_news(user)
    print(news)

def update_user(user):
    response = requests.put(f"{url_api}/{user['id']}", json= user)
    return True if response.status_code == 200 else False

for user in users:
    sucess = update_user(user)
    print(f"User {user['name']} updated? {sucess}!")