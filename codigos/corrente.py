
# Esse código vai criar um dicionário, onde cada posição do dicionario vai ser um bloco na sequencia

from blocos import Bloco
from transacoes import gerar_transacoes

def gerar_corrente(qntd_blocos_na_corrente):
    contador = 1
    corrente = {}

    # Criando o primeiro bloco da corrente fora do loop
    bloco1 = Bloco(hash_bloco_anterior="0", indice=1, transacoes=gerar_transacoes(10)) # como é o primeiro bloco o hash do bloco anterior é 0
    bloco1.minerar_bloco() # para gerar o hash_bloco_atual, tempo_mineracao, e o nonce para o bloco
    corrente["Bloco 1"] = bloco1

    while contador < qntd_blocos_na_corrente:
        corrente[f"Bloco {contador+1}"] = Bloco(
            hash_bloco_anterior=corrente[f"Bloco {contador}"].hash_bloco_atual,
            indice=contador+1,
            transacoes= gerar_transacoes(10))

        corrente[f"Bloco {contador+1}"].minerar_bloco() # para gerar o hash_bloco_atual, tempo_mineracao, e o nonce para o bloco

        contador += 1
        
    return corrente
    
    

if __name__ == "__main__":
    minha_corrente = gerar_corrente(5)
    for i in range(1,len(minha_corrente)+1):
        print("Posição:", minha_corrente[f"Bloco {i}"].indice)
        print("Hash", minha_corrente[f"Bloco {i}"].hash_bloco_atual)
        print("\n")

