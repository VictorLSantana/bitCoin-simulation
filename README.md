# Simulação simplificada de blockchain e prova de trabalho

Projeto em Python usando POO que simula dois mecanismos centrais de uma blockchain como a do Bitcoin, o **encadeamento de blocos por hash** e a **prova de trabalho**, e analisa como o tempo de mineração cresce com a dificuldade.

É uma simulação didática: não há rede, consenso entre participantes, assinaturas digitais, saldos nem recompensa aos mineradores.

## A corrente

![Corrente de blocos](graficos/corrente4.png)

Cada bloco guarda:

| Atributo | Descrição |
|---|---|
| `indice` | Posição do bloco na corrente, que também define a dificuldade |
| `transacoes` | 4 transações aleatórias, como `Maria enviou 150.25VC para Pedro` |
| `hash_bloco_anterior` | Hash do bloco anterior (`"0"` no primeiro) |
| `nonce` | Número encontrado na mineração |
| `hash_bloco_atual` | Hash válido do bloco |
| `tempo_mineracao` | Tempo gasto, em segundos |

## Como um bloco é minerado

Os dados do bloco são concatenados em um único texto e passados pelo SHA-256:

```python
texto = str(indice) + transacoes + hash_bloco_anterior + str(nonce)
novo_hash = sha256(texto.encode("ascii")).hexdigest()
```

O objetivo é achar um **nonce** que faça o hash começar com uma quantidade de zeros igual ao índice do bloco. Não há como calcular esse número diretamente: o programa testa 0, 1, 2, 3... até o hash atender à regra.

Como o hash é hexadecimal (16 valores por caractere), cada zero a mais multiplica por 16 o número médio de tentativas. Na dificuldade *d*, são em média **16^d**.

Cada bloco inclui o hash do anterior no próprio cálculo. Por isso, alterar um bloco antigo mudaria o hash dele e quebraria a ligação com os seguintes.

## Geração dos dados

Gerar dados para a análise foi a parte difícil do projeto. Cada amostra exige minerar uma corrente inteira, e o custo cresce exponencialmente: na base atual, o bloco 6 concentra cerca de **93% do tempo de mineração**. Somados, os tempos registrados dão cerca de 28 minutos.

Para não repetir esse processo a cada análise, os dados são salvos na pasta `dados/`, com a quantidade de blocos e de amostras (correntes) no nome:

`dados/df-6_blocos-30_amostras.csv`

Cada linha é uma corrente e cada coluna é o tempo de mineração de um bloco.

## Análise

### Todos os blocos

![Tempo por dificuldade](graficos/tempoXdificuldade-6_blocos-30_amostras.png)

A escala vertical é logarítmica e o losango preto marca a mediana.

- O tempo cresce de forma aproximadamente exponencial: do bloco 2 ao 6, a média se multiplica por algo entre 11 e 27 a cada nível, coerente com o fator teórico de 16 para uma amostra de 30.
- Há grande variação dentro de uma mesma dificuldade, pois encontrar o nonce depende de sorte. No bloco 6, o tempo foi de 4 a 223 segundos.
- Nos blocos 1 e 2 os tempos ficam no limite da precisão registrada (4 casas decimais). Valores iguais a zero, como 17 das 30 amostras do bloco 1, não aparecem na escala log.

### Blocos individuais

![Bloco 6](graficos/linha_mediana-Bloco%206-30_amostras.png)

Cada gráfico mostra as 30 amostras de um bloco. A área sombreada vai do mínimo ao máximo, e a legenda traz também a mediana. As amostras são independentes: a linha serve para visualizar a oscilação, não uma tendência no tempo.

No bloco 6, a média (52 s) é mais que o dobro da mediana (23 s): a maioria das minerações é relativamente rápida, e algumas muito demoradas puxam a média para cima.

| Bloco | Mediana (s) | Média (s) | Máximo (s) |
|---|---|---|---|
| 3 | 0,008 | 0,013 | 0,050 |
| 4 | 0,115 | 0,145 | 0,424 |
| 5 | 2,52 | 3,93 | 14,83 |
| 6 | 22,56 | 52,19 | 223,36 |

Gráficos dos demais blocos: [1](graficos/linha_mediana-Bloco%201-30_amostras.png), [2](graficos/linha_mediana-Bloco%202-30_amostras.png), [3](graficos/linha_mediana-Bloco%203-30_amostras.png), [4](graficos/linha_mediana-Bloco%204-30_amostras.png), [5](graficos/linha_mediana-Bloco%205-30_amostras.png).

## Como executar

Requer Python 3.13+ e [uv](https://docs.astral.sh/uv/). Os scripts usam caminhos relativos, então rode de dentro da pasta `codigos`:

```bash
uv sync
cd codigos
uv run desenhar_blocos.py
uv run grafico_dificuldadeXtempo.py
```

Para gerar uma nova base, use `coletar_dados(qtde_blocos, amostras)` em `grafico_dificuldadeXtempo.py`.

## Estrutura

```
codigos/    blocos, transações, corrente, desenho e gráficos
dados/      bases de tempos de mineração
graficos/   imagens geradas
```