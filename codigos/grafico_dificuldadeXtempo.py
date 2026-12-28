
from corrente import gerar_corrente

import matplotlib.pyplot as plt
import pandas as pd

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
      
    # Salva o df para futuras análises  
    df.to_csv(f"../dados/df-{qtde_blocos}_blocos-{amostras}_amostras.csv")
    
    return df

        
def plotar_grafico_scatter(df):
    n_linhas, n_colunas = df.shape # número de linhas e colunas
    nome_colunas = list(df.columns) # lista com nome das colunas
    
    plt.figure(figsize=(12,8)) # tamanho da figura        
    
    for bloco in nome_colunas: # iterando nos elementos da lista de nomes das colunas
        # x -> ["Bloco n"] ... ["Bloco n"] - n_linha vezes
        # y -> coluna Bloco n
        
        plt.scatter([bloco] * n_linhas, df[bloco], label=bloco, s=80, alpha=0.8)
        plt.scatter(bloco, df[bloco].median(), color="black", s=90, marker="D",zorder=5, label="Mediana" if bloco==f"Bloco {n_colunas}" else "")
        

    plt.yscale("log")
    plt.ylim(bottom=0.00001)
    plt.ylim(top=1000)
    plt.ylabel("Tempo de execução em segundos")
    
    plt.xlabel("Qtde de zeros no início da hash (dificuldade)")
    
    plt.title(f"Tempo de mineração para cada dificuldade com {n_linhas} correntes")
    
    
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.legend(title='Blocos')
    plt.savefig(f"../graficos/tempoXdificuldade-{n_colunas}_blocos-{n_linhas}_amostras.png")
    plt.show()

def plotar_grafico_linha(df):
    
    n_linhas, n_colunas = df.shape # número de linhas e colunas
    nome_colunas = list(df.columns) # lista com nome das colunas
    
    for bloco in nome_colunas:
        minimo = df[bloco].min()
        maximo = df[bloco].max()
        mediana = round(df[bloco].median(),4)
        correntes = range(1,n_linhas+1)
        
        plt.figure(figsize=(12, 8))
        # Linha de tempos
        plt.plot(correntes, df[bloco], color="tab:blue", linewidth=5)
        # Área sombreada (min e max)
        plt.fill_between(correntes, minimo, maximo, color="tab:blue", alpha=0.25,
                         label=f"Mínimo={minimo}\nMáximo={maximo}\nDelta={maximo-minimo}\nMediana={mediana}"
                         )
        
        plt.yscale("log")
        plt.ylim(bottom=10**(-9))
        plt.ylim(top=1000)
        plt.ylabel("Tempo de execução em segundos")
        
        plt.xticks(range(1, n_linhas+1))
        plt.xlim(1, n_linhas)
        plt.xlabel(f"Amostras para o {bloco}")
        
        plt.title(f"Tempo de mineração para {bloco} com {n_linhas} amostras")
        
        
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.legend(title='Variação')
        plt.savefig(f"../graficos/linha_mediana-{bloco}-{n_linhas}_amostras.png")
        plt.show()


     
       

    
        
if __name__ == "__main__":
    #df = coletar_dados(qtde_blocos=6, amostras=30)
    df = pd.read_csv("../dados/df-6_blocos-30_amostras.csv", index_col=0)
    #plotar_grafico_scatter(df)
    plotar_grafico_linha(df)
    print(df)
    
    
        