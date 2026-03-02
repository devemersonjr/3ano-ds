import requests

for c in range(0,3):
    cep = input("CEP: ")
    url = f"https://viacep.com.br/ws/{cep}/json/"
    response = requests.get(url)

    if response.status_code == 200:
        dados = response.json()
        print(f"Rua: {dados['logradouro']}")
        print(f"Bairro: {dados['bairro']}")
        print(f"Cidade: {dados['localidade']}")
        print()
    else:
        print(f"Erro ao buscar CEP: {response.status_code}")
print()