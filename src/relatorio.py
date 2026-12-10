import pandas as pd
from src.automacao import resultados

def relatorio():
    df = pd.DataFrame(resultados)
    df.to_excel("output/relatorio.xlsx", index=False)
