import requests

# 1 - Versão e métodos da biblioteca
# print(requests.__version__)
# print(dir(requests))

# 2 - Realizando Requisição GET
link = 'https://www.google.com.br/search?q=Corinthans'

requisicao = requests.get(link)
print(requisicao)
print(requisicao.status_code)
print(requisicao.text)