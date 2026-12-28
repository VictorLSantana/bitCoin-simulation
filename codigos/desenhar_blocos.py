
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

from corrente import gerar_corrente

LARGURA, ALTURA, ESPACO = 4.2, 3.4, 0.9
CORES = ["#1f77b4", "#d62728", "#2ca02c", "#9467bd", "#e67e22", "#8c564b"]


def abreviar(hash_bloco):
    """Mantém o começo (com os zeros) e o final do hash."""
    if len(hash_bloco) <= 16:
        return hash_bloco
    return f"{hash_bloco[:10]}…{hash_bloco[-4:]}"


def desenhar(corrente):
    """Desenha a corrente {"Bloco 1": Bloco, ..., "Bloco n": Bloco}."""
    n = len(corrente)
    total = n * (LARGURA + ESPACO) - ESPACO

    # cada unidade do desenho vale 1 polegada, para o texto caber nos cartões
    fig, ax = plt.subplots(figsize=(13,8))
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)

    for i in range(n):
        nome = f"Bloco {i + 1}"
        bloco = corrente[nome]
        x = i * (LARGURA + ESPACO)
        meio = x + LARGURA / 2

        ax.add_patch(FancyBboxPatch(
            (x, 0), LARGURA, ALTURA,
            boxstyle="round,pad=0,rounding_size=0.2",
            facecolor="#f5f8ff", edgecolor="#2b5cab", linewidth=2,
        ))

        ax.text(meio, 3.05, nome, ha="center", va="center", weight="bold", fontsize=14)

        # as transações já vêm abreviadas do gerar_transacoes
        ax.text(meio, 2.2, bloco.transacoes, ha="center", va="center", fontsize=9, linespacing=1.4)

        ax.text(meio, 1.4, f"nonce: {bloco.nonce:,}".replace(",", "."),
                ha="center", va="center", fontsize=10)
        ax.text(meio, 1.1, f"tempo: {bloco.tempo_mineracao} s",
                ha="center", va="center", fontsize=10)

        # o hash de um bloco tem a mesma cor do "anterior" do bloco seguinte
        ax.text(meio, 0.65, f"anterior: {abreviar(bloco.hash_bloco_anterior)}",
                ha="center", va="center", family="monospace", fontsize=9,
                color=CORES[(i - 1) % len(CORES)] if i > 0 else "gray")
        ax.text(meio, 0.3, f"hash: {abreviar(bloco.hash_bloco_atual)}",
                ha="center", va="center", family="monospace", fontsize=9,
                color=CORES[i % len(CORES)], weight="bold")

        if i > 0:
            ax.annotate(
                "", xy=(x, ALTURA / 2), xytext=(x - ESPACO, ALTURA / 2),
                arrowprops=dict(arrowstyle="->", linewidth=2),
            )

    ax.set_xlim(-0.2, total + 0.2)
    ax.set_ylim(-0.2, ALTURA + 0.2)
    ax.axis("off")

    plt.savefig(f"../graficos/corrente{n}.png", dpi=200)
    plt.show()


if __name__ == "__main__":
    desenhar(gerar_corrente(4))