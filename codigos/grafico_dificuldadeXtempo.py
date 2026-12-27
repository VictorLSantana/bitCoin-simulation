
from corrente import gerar_corrente

import matplotlib.pyplot as plt
import pandas as pd


        
def plotar_grafico_scatter(df):
    n_linhas = df.shape[0] # número de linhas
    nome_colunas = list(df.columns) # lista com nome das colunas
    
    plt.figure(figsize=(12,8)) # tamanho da figura        
    
    for bloco in nome_colunas: # iterando nos elementos da lista de nomes das colunas
        # x -> ["Bloco n"] ... ["Bloco n"] - n_linha vezes
        # y -> coluna Bloco n
        plt.scatter([bloco] * n_linhas, df[bloco], label=bloco, s=80, alpha=0.8)

    
    plt.xlabel("Qtde de zeros no início da hash (dificuldade)")
    plt.ylabel("Tempo de execução em segundos")
    plt.title("Tempo de mineração para cada dificuldade")
    
    
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.legend(title='Blocos', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.savefig("../graficos/tempoXdificuldade_v2.png")
    plt.show()

def coletar_dados(qtde_blocos, amostras):
    """
    Recebe uma corrente (dicionário) e retorna um df onde
    as colunas são os nomes dos blocos (Bloco 1, Bloco 2, ...)
    e as  linhas com cada tempo de mineração do respectivo bloco
    qtde_blocos -> Colunas
    amostras    -> Linhas
    
    """
    
    blocos = list(gerar_corrente(qtde_blocos).keys()) # pegando nome das colunas "Bloco 1", "Bloco 2", ...
    data = []
    index = []
    
    for linha in range(amostras): # qtde de linhas(amnostras)
        tempos = []
        corrente = gerar_corrente(qtde_blocos)
        for bloco in blocos:
            tempos.append(corrente[bloco].tempo_mineracao)
        data.append(tempos)
        index.append(f"Corrente {linha+1}")
        print(f"Corrente {linha+1} concluída")
        
    # Depois de gerar todas as amostras (dentro do loop), crio o df (fora do loop)  
    df = pd.DataFrame(columns=blocos, data=data, index=index)
        
    return df
    

    
        
if __name__ == "__main__":
    df = coletar_dados(qtde_blocos=5, amostras=5)
    plotar_grafico_scatter(df)
    print(df)
    
    
        