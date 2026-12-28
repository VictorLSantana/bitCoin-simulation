
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from corrente import gerar_corrente

# dados de exemplo: troque pelos dos seus blocos
blocos = [
    {"indice": 1, "transacoes": "Alice → Bob: 5VC", "anterior": "000000…0000", "hash": "0a3f9c…71be"},
    {"indice": 2, "transacoes": "Bob → Carol: 2VC", "anterior": "0a3f9c…71be", "hash": "00b81d…4e02"},
    {"indice": 3, "transacoes": "Carol → Alice: 1VC", "anterior": "00b81d…4e02", "hash": "000c57…a9d1"},
    {"indice": 4, "transacoes": "Carol → Alice: 1VC", "anterior": "00b81d…4e02", "hash": "000c57…a9d1"},
    {"indice": 5, "transacoes": "Carol → Alice: 1VC", "anterior": "00b81d…4e02", "hash": "000c57…a9d1"},
    {"indice": 6, "transacoes": "Carol → Alice: 1VC", "anterior": "00b81d…4e02", "hash": "000c57…a9d1"},
]

LARGURA, ALTURA, ESPACO = 3, 2, 1
total = len(blocos) * (LARGURA + ESPACO) - ESPACO

fig, ax = plt.subplots(figsize=(total * 1.1, 3))

for i, bloco in enumerate(blocos):
    x = i * (LARGURA + ESPACO)

    ax.add_patch(FancyBboxPatch(
        (x, 0), LARGURA, ALTURA,
        boxstyle="round,pad=0,rounding_size=0.2",
        facecolor="#eef4ff", edgecolor="#2b5cab", linewidth=2,
    ))

    meio = x + LARGURA / 2
    ax.text(meio, 1.65, f"Bloco {bloco['indice']}", ha="center", weight="bold", fontsize=13)
    ax.text(meio, 1.15, bloco["transacoes"], ha="center", fontsize=10)
    ax.text(meio, 0.65, f"anterior: {bloco['anterior']}", ha="center", family="monospace", fontsize=9)
    ax.text(meio, 0.25, f"hash: {bloco['hash']}", ha="center", family="monospace", fontsize=9)

    if i > 0:  # seta do bloco anterior até este
        ax.annotate(
            "", xy=(x, ALTURA / 2), xytext=(x - ESPACO, ALTURA / 2),
            arrowprops=dict(arrowstyle="->", linewidth=2),
        )

ax.set_xlim(-0.2, total + 0.2)
ax.set_ylim(-0.2, ALTURA + 0.2)
ax.axis("off")
#plt.savefig("corrente.png", dpi=200, bbox_inches="tight")
#plt.show()

if __name__ == "__main__":
    minha_corrente = gerar_corrente(6)
    for bloco in minha_corrente:
        print(
"------------------------------\n",
bloco,"\n", # nome do bloco
minha_corrente[bloco].hash_bloco_anterior,"\n",
minha_corrente[bloco].hash_bloco_atual,"\n",
minha_corrente[bloco].transacoes,"\n",
minha_corrente[bloco].tempo_mineracao,"\n",
minha_corrente[bloco].nonce,"\n"
            )