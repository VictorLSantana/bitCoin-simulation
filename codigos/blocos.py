
from hashlib import sha256
import time

class Bloco:
    def __init__(self, hash_bloco_anterior, indice, transacoes):
        self.hash_bloco_anterior = hash_bloco_anterior
        self.indice = indice
        self.transacoes = transacoes
        self.dificuldade = indice # dificuldade é a quantidade de zeros que o hash tem que começar, isso equivale ao indice do bloco
        self.hash_bloco_atual = None # será gerado após a mineracao, comeca como None
        self.tempo_mineracao = None # será gerado após a mineracao, comeca como None
        self.nonce = None # será gerado após a mineracao, comeca como None
    
    def aplicar_sha256(self, texto: str):
        """
        - A função sha256 só aceita a entrada em bytes, por isso o encode("ascii"), criando um literal do tipo byte.
        - O .hexdigest() converte o resultado binário do hash em uma representação hexadecimal legível
        - SHA-256 sempre produz 256 bits (32 bytes)
        """
        return sha256(texto.encode("ascii")).hexdigest()
    
    def minerar_bloco(self):
        """
        Verifica se, após a concatenacao do indice + transacoes + hash_bloco_anterior + nonce (variavel de interesse para prova de trabalho)  
        o novo hash gerado pelo sha256 comeca com a quantidade de zeros desejada,
        retornando o nonce, o hash gerado e o tempo decorrido.
        """
        nonce = 0
        inicio = time.time()
        while True:
            texto = str(self.indice) + self.transacoes + self.hash_bloco_anterior + str(nonce)
            novo_hash = self.aplicar_sha256(texto)
    
            if novo_hash.startswith("0" * self.dificuldade):
                tempo_decorrido = time.time() - inicio
                tempo_decorrido = round(tempo_decorrido, 4) # arredondando o tempo para 4 casas
                
                self.hash_bloco_atual = novo_hash # adicionando o hash atual do bloco
                self.tempo_mineracao = tempo_decorrido # adicionando o tempo de mineracao do bloco
                self.nonce = nonce # adicionando o nonce que fez prova de trabalho
                
                return nonce, novo_hash, tempo_decorrido # termina o metodo
            
            else: nonce += 1
            
if __name__ == "__main__":
    bloco1 = Bloco(hash_bloco_anterior="0", indice=6, transacoes= "Alice enviou 3VC para Bob")
    
    nonce, novo_hash, tempo_decorrido = bloco1.minerar_bloco()
    print(f"Dificuldade: {bloco1.dificuldade}, Nonce:{nonce}; Hash: {novo_hash}; Tempo: {tempo_decorrido} segundos")
    print(bloco1.hash_bloco_atual)