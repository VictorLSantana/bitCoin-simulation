
# Gerar uma lista com strings do tipo
# X enviou YVC para Z, onde X != de Z

import random

def qtd_VC_aleatoria():
    return round(random.uniform(0.01, 25000), 2)

def dois_nomes_diferentes():
    lista_nomes = [
    "João",
    "Maria",
    "Pedro",
    "Ana",
    "Lucas",
    "Juliana",
    "Gabriel",
    "Beatriz",
    "Rafael",
    "Camila",
    "Felipe",
    "Mariana",
    "Gustavo",
    "Larissa",
    "Bruno",
    "Fernanda",
    "Matheus",
    "Isabela",
    "Eduardo",
    "Carolina",
    "Thiago",
    "Amanda",
    "Leonardo",
    "Letícia",
    "Victor",
    "Gabriela",
    "Henrique",
    "Júlia",
    "André",
    "Bianca"
    ] 
    nome1 = lista_nomes[random.randint(0, len(lista_nomes)-1)]
    nome2 = lista_nomes[random.randint(0, len(lista_nomes)-1)]
    while nome1 == nome2:
        nome2 = lista_nomes[random.randint(0, len(lista_nomes)-1)]
    return nome1, nome2

def gerar_transacoes(qtd):
    contador = 0
    transacoes = ""
    while contador < qtd:
        nome1, nome2 = dois_nomes_diferentes()
        dinheiro = qtd_VC_aleatoria()
        transacao = f"{nome1} enviou {dinheiro}VC para {nome2}"
        transacoes = transacoes+transacao+"\n"
        contador += 1
    return transacoes
    

if __name__ == "__main__":
    # contador = 0
    # i = 100
    # while contador < i:
    #     nome1, nome2 = dois_nomes_diferentes()
    #     dinheiro = qtd_VC_aleatoria()
    #     print(f"{nome1} enviou {dinheiro}VC para {nome2}")
    #     contador += 1
    print(gerar_transacoes(10))