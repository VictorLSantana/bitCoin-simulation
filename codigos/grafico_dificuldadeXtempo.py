
from corrente import gerar_corrente
import matplotlib.pyplot as plt
import pandas as pd


def coletar_dados(corrente):
    tempos = []
    dificuldades = []
    contador = 1
    dificuldade = 1
    
    for i in range(1,len(corrente)+1):
        dificuldades.append(corrente[f"Bloco {i}"].indice)
        tempos.append(corrente[f"Bloco {i}"].tempo_mineracao)
    
        print(f"""
Dificuldade: {corrente[f"Bloco {i}"].indice};
Nonce: {corrente[f"Bloco {i}"].nonce};
Hash: {corrente[f"Bloco {i}"].hash_bloco_atual};
Tempo: {corrente[f"Bloco {i}"].tempo_mineracao} segundos"""
                  )
        
        contador += 1
        dificuldade += 1
    
    return tempos, dificuldades
        
        
def plotar_grafico(tempos, dificuldades):
    plt.scatter(tempos, dificuldades)
    plt.xscale("log")
    
    plt.xlabel("Tempo de execução em segundos")
    plt.ylabel("Qtde de zeros no início da hash (dificuldade)")
    plt.title(f"Tempo de mineração para dificuldade {max(dificuldades)}")
    
    plt.grid(True)
    plt.savefig(f"../graficos/tempoXdificuldade {max(dificuldades)}.png")
    plt.show()
    
def gerar_df_tempos(qtde_blocos, amostras):
    """
    Recebe uma corrente (dicionário) e retorna um df onde
    as colunas são os nomes dos blocos (Bloco 1, Bloco 2, ...)
    e as  linhas com cada tempo de mineração do respectivo bloco
    qtde_blocos -> Colunas
    amostras    -> Linhas
    
    """
    
    blocos = list(gerar_corrente(qtde_blocos).keys()) # pegando nome das colunas "Bloco 1", "Bloco 2", ...
    data = []
    
    for linha in range(amostras): # qtde de linhas(amnostras)
        tempos = []
        corrente = gerar_corrente(qtde_blocos)
        for bloco in blocos:
            tempos.append(corrente[bloco].tempo_mineracao)
        data.append(tempos)
        print(f"Amostra {linha} concluída")
        
        df = pd.DataFrame(columns=blocos, data=data)
        
    return df
    

    
        
if __name__ == "__main__":
    df = gerar_df_tempos(qtde_blocos=5, amostras=15)
    print(df)
    
    
        