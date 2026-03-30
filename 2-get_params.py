import requests

# 1 - API JsonPlaceholder
url = 'https://jsonplaceholder.typicode.com/posts/'

# 2 - Adicionando um payload
payload = {
    "id": [1, 2, 3, 4, 5],
    "userId": 1
}

# 3 - Realizando requisição
response = requests.get(url, params=payload)

print(response)
print(response.json())

# 4 - Melhorar a legibilidade
response_json = response.json()
for i in response:
    print(i, '\n')