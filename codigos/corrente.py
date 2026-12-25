
from blocos import Bloco
#Esse código vai criar um dicionário, onde cada posição do dicionario vai ser um bloco na sequencia

qntd_blocos_na_corrente = 6
contador = 0
corrente = {}
corrente["Bloco 1"] = Bloco(hash_bloco_anterior="0", indice=1, transacoes= "Alice enviou 3VC para Bob")


while contador < qntd_blocos_na_corrente:
    corrente[f"Bloco {contador+1}"] = Bloco(hash_bloco_anterior="0", indice=contador+1, transacoes= "Alice enviou 3VC para Bob")
    
