
from main import aplicar_sha256, minerar_bloco
import matplotlib.pyplot as plt

# Definindo alguns numeros arbitrarios
hash_anterior = "abc"
num_bloco = 15
transacoes = """
Maria enviou 10VC para Joao
Pedro enviou 0.3VC para Gustavo
Lucas enviou 255VC para Milena
Juliana enviou 10000VC para Fernanda
"""

def coletar_dados(hash_anterior, num_bloco, transacoes, iteracoes):
    tempos = []
    dificuldades = []
    
    contador = 1
    dificuldade = 1
    while contador <= iteracoes:
        nonce, novo_hash, tempo_decorrido = minerar_bloco(hash_anterior, num_bloco, transacoes, dificuldade)
        
        tempo_decorrido = round(tempo_decorrido, 4)
        
        tempos.append(tempo_decorrido)
        dificuldades.append(dificuldade)
        
        print(f"Dificuldade: {dificuldade}, Nonce:{nonce}; Hash: {novo_hash}; Tempo: {tempo_decorrido} segundos")
        
        contador += 1
        dificuldade += 1
    
    return tempos, dificuldades
        
        
def plotar_grafico(tempos, dificuldades):
    plt.plot(tempos, dificuldades)
    
    plt.xlabel("Tempo de execução em segundos")
    plt.ylabel("Qtde de zeros no início da hash (dificuldade)")
    plt.title("Tempo de mineração por dificuldade")
    
    plt.grid(True)
    plt.show()

    
        
if __name__ == "__main__":
    tempos, dificuldades = coletar_dados(hash_anterior, num_bloco, transacoes, 7)
    print(tempos)
    print(dificuldades)
    plotar_grafico(tempos, dificuldades)