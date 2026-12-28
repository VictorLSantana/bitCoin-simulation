
# Gerar uma lista com strings do tipo
# X enviou YVC para Z, onde X != de Z

import random

def qtd_VC_aleatoria():
    return round(random.uniform(0.01, 25000), 2)

def dois_nomes_diferentes():
    # nomes não podem ter acento
    lista_nomes = [
    "Joao",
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
    "Leticia",
    "Victor",
    "Gabriela",
    "Henrique",
    "Julia",
    "Andre",
    "Bianca"
    ] 
    nome1 = lista_nomes[random.randint(0, len(lista_nomes)-1)]
    nome2 = lista_nomes[random.randint(0, len(lista_nomes)-1)]
    while nome1 == nome2:
        nome2 = lista_nomes[random.randint(0, len(lista_nomes)-1)]
    return nome1, nome2

def gerar_transacoes(qtd):
    contador = 1
    transacoes = ""
    while contador <= qtd:
        quebra_linha = int(round(qtd/2, 0)) # quebrar linha na metade
        nome1, nome2 = dois_nomes_diferentes() # dois nomes aleatorios
        dinheiro = qtd_VC_aleatoria() # valor de VC aleatorio
        transacao = f"{nome1} enviou {dinheiro}VC para {nome2}" # montando uma transacao
        
        if contador == quebra_linha:
            transacoes = transacoes+transacao+"\n            ...                \n"
        else:
            transacoes = transacoes+transacao+"\n"
        
        contador += 1
    transacoes = transacoes.removesuffix("\n") # remove a última quebra de linha
    transacoes = transacoes.removeprefix("") # remove primeiro espaco vazio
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
