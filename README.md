
# RoboCadastro CEP 

Automação de cadastro de clientes utilizando Python, Pandas, Requests e Playwright.

## Sobre o projeto

O RoboCadastro CEP é um projeto de automação que realiza a leitura de dados de clientes em uma planilha Excel, consulta informações de endereço através da API ViaCEP e utiliza o Playwright para preencher automaticamente um formulário web.

Ao final da execução, o projeto gera um relatório em Excel com os resultados dos cadastros.

## Tecnologias utilizadas

- **Python:** linguagem principal do projeto.
- **Pandas:** leitura e manipulação de planilhas.
- **Requests:** comunicação com a API ViaCEP.
- **Playwright:** automação e preenchimento de formulários web.
- **OpenPyXL:** integração com arquivos Excel.

## Funcionamento

1. Criação da planilha Excel com os dados dos clientes.
2. Leitura dos dados utilizando Pandas.
3. Consulta dos CEPs na API ViaCEP.
4. Organização dos dados retornados pela API.
5. Preenchimento automático do formulário utilizando Playwright.
6. Geração de um relatório final em Excel.

## Estrutura do projeto

```text
RoboCadastro-CEP/
│
├── data/
│   └── clientes.xlsx
│
├── output/
│   └── relatorio_final.xlsx
│
├── src/
│   ├── api.py
│   ├── automacao.py
│   ├── planilha.py
│   └── relatorio.py
│
├── main.py
├── requirements.txt
└── .gitignore
```

## Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/LuizVictorCaetano/RoboCadastro_CEP.git
```

### 2. Entre na pasta do projeto

```bash
cd RoboCadastro-CEP
```

### 3. Crie um ambiente virtual

```bash
python -m venv venv
```

### 4. Ative o ambiente virtual

Windows:

```bash
venv\Scripts\activate
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Instale o navegador do Playwright

```bash
playwright install chromium
```

### 7. Execute o projeto

```bash
python main.py
```

## Objetivo

Este projeto foi desenvolvido com o objetivo de praticar automação de processos (RPA), integração com APIs, manipulação de dados e geração de relatórios utilizando Python.

---

**Projeto desenvolvido para fins de estudo e portfólio.**
