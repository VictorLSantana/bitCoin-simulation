
from corrente import gerar_corrente
import matplotlib.pyplot as plt
import pandas as pd


        
def plotar_grafico(tempos, dificuldades):
    plt.plor(tempos, dificuldades)
    plt.xscale("log")
    
    plt.xlabel("Tempo de execução em segundos")
    plt.ylabel("Qtde de zeros no início da hash (dificuldade)")
    plt.title(f"Tempo de mineração para dificuldade {max(dificuldades)}")
    
    plt.grid(True)
    plt.savefig(f"../graficos/tempoXdificuldade {max(dificuldades)}.png")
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
    df = coletar_dados(qtde_blocos=6, amostras=10)
    
    print(df)
    
    plt.scatter(df.loc["Corrente 1", :] ,list(df.columns))
    plt.scatter(df.loc["Corrente 2", :] ,list(df.columns))
    plt.scatter(df.loc["Corrente 3", :] ,list(df.columns))
    plt.scatter(df.loc["Corrente 4", :] ,list(df.columns))
    plt.scatter(df.loc["Corrente 5", :] ,list(df.columns))
    plt.scatter(df.loc["Corrente 6", :] ,list(df.columns))
    plt.scatter(df.loc["Corrente 7", :] ,list(df.columns))
    plt.scatter(df.loc["Corrente 8", :] ,list(df.columns))
    plt.scatter(df.loc["Corrente 9", :] ,list(df.columns))
    plt.scatter(df.loc["Corrente 10", :] ,list(df.columns))
    
    plt.legend((df.index.to_list()))
    
    plt.xlabel("Tempo de execução em segundos")
    plt.ylabel("Qtde de zeros no início da hash (dificuldade)")
    plt.title("Tempo de mineração para cada dificuldade")
    
    
    plt.grid(True)
    plt.savefig("../graficos/tempoXdificuldade_v2.png")
    
    plt.show()
    
    
    
        