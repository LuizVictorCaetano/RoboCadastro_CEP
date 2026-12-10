import requests
import pandas as pd

pessoa_com_endereco = []

df = pd.read_excel("data/clientes.xlsx")

def api():

    for indice, cliente in df.iterrows():
        cep = cliente["CEP"]

        respostas = requests.get(
            f"https://viacep.com.br/ws/{cep}/json/",
            timeout=10
        )
        try:
            respostas.raise_for_status()
            dados = respostas.json()

            if "erro" in dados:
                print("cep nao encontrado")
            else:
                print(dados["logradouro"])
                print(dados["localidade"])

            pessoa = {
                "primeiro_nome":cliente["Primeiro Nome"],
                "ultimo_nome":cliente["Ultimo Nome"],
                "email":cliente["Email"],
                "idade":cliente["Idade"],
                "CEP":cep,
                "logradouro":dados["logradouro"],
                "localidade":dados["localidade"],
                "bairro":dados["bairro"],
                "regiao":dados["regiao"],
                "senha":cliente["Senha"],
                "telefone":cliente["Telefone"],
                "genero":cliente["Genero"],
                "hobbies":cliente["Hobbies"],
                "pais":cliente["Pais"],
            }

            pessoa_com_endereco.append(pessoa)

        except requests.exceptions.HTTPError as err:
            print(err)
        except requests.exceptions.JSONDecodeError:
            print("a api nao retornou um json valido")
        except requests.exceptions.RequestException as err:
            print(err)

    print(pessoa_com_endereco)
