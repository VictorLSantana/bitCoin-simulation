
# Esse código vai criar um dicionário, onde cada posição do dicionario vai ser um bloco na sequencia

from blocos import Bloco
from transacoes import gerar_transacoes
from hashlib import sha256

qntd_blocos_na_corrente = 6
contador = 1
corrente = {}

# Criando o primeiro bloco da corrente fora do loop
bloco = Bloco(hash_bloco_anterior="0", indice=1, transacoes=gerar_transacoes(10))
nonce, novo_hash, tempo_decorrido = bloco.minerar_bloco() # para gerar o hash_bloco_atual para o bloco
corrente["Bloco 1"] = bloco

while contador < qntd_blocos_na_corrente:
    corrente[f"Bloco {contador+1}"] = Bloco(
        hash_bloco_anterior=corrente[f"Bloco {contador}"].hash_bloco_atual,
        indice=contador+1,
        transacoes= gerar_transacoes(10))
        
    corrente[f"Bloco {contador+1}"].minerar_bloco() # para gerar o hash_bloco_atual para o bloco
    
    contador += 1
    
if __name__ == "__main__":
    print(corrente["Bloco 5"].hash_bloco_atual)

