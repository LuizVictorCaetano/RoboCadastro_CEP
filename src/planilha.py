import pandas as pd

dados = {
    "Primeiro Nome":["João","Maria","Pedro"],
    "Ultimo Nome":["Silva","Souza","Santos"],
    "Email":["joão@email.com","maria@email.com","pedro@gmail.com"],
    "Idade":[20,34,25],
    "CEP":[13010001,20040002,30130010],
    "Senha":[123456789,234567891,345678912],
    "Telefone":[9112321231,2143572489,4375189402],
    "Genero":["Masculino","Feminino","Masculino"],
    "Hobbies":["Leitura","Ciclismo","Jogos"],
    "Pais":["Brasil","Brasil","Brasil"],
}

def planilha():

    df = pd.DataFrame(dados)
    df.to_excel("data/clientes.xlsx", index=False)
