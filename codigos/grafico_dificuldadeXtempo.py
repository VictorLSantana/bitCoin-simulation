
from corrente import gerar_corrente
import matplotlib.pyplot as plt


def coletar_dados(corrente):
    tempos = []
    dificuldades = []
    contador = 1
    dificuldade = 1
    iteracoes = len(corrente)
    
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
    
    plt.xlabel("Tempo de execução em segundos")
    plt.ylabel("Qtde de zeros no início da hash (dificuldade)")
    plt.title("Tempo de mineração por dificuldade")
    
    plt.grid(True)
    plt.savefig(f"../graficos/tempoXdificuldade{len(dificuldades)}.png")
    plt.show()

    
        
if __name__ == "__main__":
    minha_corrente = gerar_corrente(6)
    tempos, dificuldades = coletar_dados(minha_corrente)
    #print(tempos)
    #print(dificuldades)
    #print(tempos[-1])
    plotar_grafico(tempos, dificuldades)