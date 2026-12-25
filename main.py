
from hashlib import sha256
import time


def aplicar_sha256(texto: str):
    """
    - A função sha256 só aceita a entrada em bytes, por isso o 'b' na frente da string, criando um literal do tipo byte.
    - O .hexdigest() converte o resultado binário do hash em uma representação hexadecimal legível
    - SHA-256 sempre produz 256 bits (32 bytes)
    """
    return sha256(texto.encode("ascii")).hexdigest()

def minerar_bloco(hash_anterior, num_bloco, transacoes, qtde_zeros):
    """
    Verifica se, após a concatenacao do num_bloco + transacoes + hash_anterior + nonce (variavel de interesse)  
    o novo hash gerado pelo sha256 comeca com a quantidade de zeros desejada,
    retornando o nonce, o hash gerado e o tempo decorrido.
    """
    nonce = 0
    inicio = time.time()
    while True:
        texto = str(num_bloco) + transacoes + hash_anterior + str(nonce)
        novo_hash = aplicar_sha256(texto)

        if novo_hash.startswith("0" * qtde_zeros):
            tempo_decorrido = time.time() - inicio
            return nonce, novo_hash, tempo_decorrido # termina a funcao
        
        else: nonce += 1
        


if __name__ == "__main__":
    # Definindo alguns numeros arbitrarios
    hash_anterior = "abc"
    num_bloco = 15
    transacoes = """
    Maria enviou 10VC para Joao
    Pedro enviou 0.3VC para Gustavo
    Lucas enviou 255VC para Alberto
    Juliana enviou 255VC para Fernanda
    """
    qtde_zeros = 6
    nonce, novo_hash, tempo_decorrido = minerar_bloco(hash_anterior, num_bloco, transacoes, qtde_zeros)
    print(f"O nonce minerado foi {nonce}, e o hash {novo_hash}")
    print(f"Tempo decorrido: {round(tempo_decorrido,2)} segundos para dificuldade {qtde_zeros}.")