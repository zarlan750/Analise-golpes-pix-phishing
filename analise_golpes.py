"""Análise de golpes de Pix e phishing — projeto 3 do portfólio.

Lê um CSV com colunas: data, tipo, canal, isca, valor, link.
Conta os golpes por tipo, canal e isca, gera 3 gráficos em graficos/
e escreve analise.md com 3 conclusões, 5 regras de detecção e o que
fazer se cair em um golpe.

Uso:
    python3 analise_golpes.py dados/golpes_exemplo.csv

Os dados de exemplo são FICTÍCIOS, criados apenas para demonstrar
a análise. Nenhum dado de vítima real é usado aqui.
"""

import csv
import os
import sys
from collections import Counter

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


COLUNAS = ["data", "tipo", "canal", "isca", "valor", "link"]

REGRAS_DETECCAO = [
    "Pressa + Pix: quem pede transferência urgente, dizendo que a conta vai ser bloqueada ou que um parente está em apuros, quase sempre é golpe. Pare e confirme por outro canal.",
    "Banco nunca pede senha, código ou Pix por telefone, WhatsApp ou e-mail. Ligação ou mensagem pedindo isso é golpe.",
    "Confira o boleto antes de pagar: beneficiário, valor e código de barras. Desconto grande em boleto enviado por e-mail ou WhatsApp é sinal de alerta.",
    "Não clique em links de atualização cadastral, fatura vencida ou prêmio recebidos por SMS ou e-mail. Abra o app oficial do banco ou da empresa.",
    "QR Code trocado: antes de pagar no caixa ou na maquininha, confira na tela se o valor e o recebedor são os esperados.",
]

O_QUE_FAZER = [
    "Ligue para o seu banco na hora, pelo app ou telefone, conteste a transação e peça o MED (Mecanismo Especial de Devolução do Pix). O pedido pode ser feito em até 80 dias, mas quanto antes, maior a chance de o dinheiro ainda estar na conta do golpista.",
    "Faça um boletim de ocorrência online, na delegacia virtual do seu estado, e guarde o número.",
    "Junte as provas: comprovante do Pix, prints da conversa, chave Pix usada e dados de quem recebeu.",
    "Se o banco negar a devolução, reclame no Banco Central e no Procon.",
]


def ler_csv(caminho):
    """Lê o CSV de golpes e devolve a lista de registros (dicionários)."""
    with open(caminho, newline="", encoding="utf-8") as f:
        leitor = csv.DictReader(f)
        if leitor.fieldnames != COLUNAS:
            raise ValueError(f"Colunas esperadas: {COLUNAS}; encontradas: {leitor.fieldnames}")
        registros = [linha for linha in leitor if linha.get("tipo")]
    return registros


def contar(registros, campo):
    """Conta quantos registros há por valor de um campo."""
    return Counter(r[campo] for r in registros)


def valor_total(registros):
    """Soma os valores informados (ignora valores inválidos)."""
    total = 0.0
    for r in registros:
        try:
            total += float(r["valor"])
        except (TypeError, ValueError):
            continue
    return total


def gerar_grafico(contagem, titulo, eixo_x, caminho_saida):
    """Gera um gráfico de barras a partir de uma contagem."""
    itens = sorted(contagem.items(), key=lambda item: (-item[1], item[0]))
    rotulos = [item[0] for item in itens]
    valores = [item[1] for item in itens]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(rotulos, valores)
    ax.set_title(titulo)
    ax.set_xlabel(eixo_x)
    ax.set_ylabel("Quantidade de golpes")
    for i, valor in enumerate(valores):
        ax.text(i, valor + 0.05, str(valor), ha="center")
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()
    fig.savefig(caminho_saida)
    plt.close(fig)


def _topos(contagem):
    """Devolve a lista de valores empatados no maior total, ordenada."""
    if not contagem:
        return []
    maior = max(contagem.values())
    return sorted(valor for valor, total in contagem.items() if total == maior)


def gerar_relatorio(registros, por_tipo, por_canal, por_isca, caminho_saida, origem):
    """Escreve analise.md com contagens, conclusões, regras e orientações."""
    total = len(registros)
    total_rs = valor_total(registros)
    top_tipos = _topos(por_tipo)
    top_canais = _topos(por_canal)
    top_iscas = _topos(por_isca)
    if len(top_iscas) == 1:
        conclusao_isca = (
            f"A isca que mais se repete é {top_iscas[0]}, com {por_isca[top_iscas[0]]} casos: "
            "o golpista cria pressa e medo (conta bloqueada, cadastro desatualizado) para a vítima agir sem conferir."
        )
    else:
        conclusao_isca = (
            f"As iscas que mais se repetem são {', '.join(top_iscas)}, com {por_isca[top_iscas[0]]} casos cada: "
            "o golpista cria pressa e medo (conta bloqueada, cadastro desatualizado) para a vítima agir sem conferir."
        )

    def tabela(contagem):
        linhas = ["| Categoria | Quantidade |", "| --- | --- |"]
        for valor, qtd in sorted(contagem.items(), key=lambda item: (-item[1], item[0])):
            linhas.append(f"| {valor} | {qtd} |")
        return "\n".join(linhas)

    conclusoes = [
        f"Os golpes mais frequentes no exemplo são {', '.join(top_tipos)}, com {por_tipo[top_tipos[0]]} casos cada — nenhum tipo domina sozinho, então a defesa precisa cobrir vários golpes ao mesmo tempo.",
        f"O canal mais usado é o {top_canais[0]} ({por_canal[top_canais[0]]} de {total} casos), seguido por e-mail e SMS. Isso mostra que o golpe quase sempre chega por uma mensagem que parece comum, não por invasão técnica.",
        conclusao_isca,
    ]

    # Formato brasileiro: R$ 15.460,00
    total_formatado = f"{total_rs:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

    texto = f"""# Análise de golpes de Pix e phishing

> **Dados de exemplo fictícios.** Os {total} golpes analisados foram inventados
> apenas para demonstrar a análise. Nenhum dado de vítima real foi usado.

- Golpes analisados: {total}
- Valor total dos golpes de exemplo: R$ {total_formatado}
- Fonte dos dados: `{origem}`

## Golpes por tipo

{tabela(por_tipo)}

## Golpes por canal

{tabela(por_canal)}

## Golpes por isca

{tabela(por_isca)}

## 3 conclusões

1. {conclusoes[0]}
2. {conclusoes[1]}
3. {conclusoes[2]}

## 5 regras para detectar o golpe

"""
    for i, regra in enumerate(REGRAS_DETECCAO, 1):
        texto += f"{i}. {regra}\n"

    texto += """
## O que fazer se cair em um golpe

"""
    for i, passo in enumerate(O_QUE_FAZER, 1):
        texto += f"{i}. {passo}\n"

    texto += """
## Nota legal

A localização ou o IP de um golpista só pode ser obtida pela polícia,
com ordem judicial. Não tente rastrear, invadir ou expor ninguém por
conta própria, e não pague nenhum "recuperador" de Pix — quase sempre
é outro golpe. A recuperação passa pelo banco (contestação e MED),
pelo boletim de ocorrência e, se preciso, por reclamação no Banco
Central e no Procon.
"""
    with open(caminho_saida, "w", encoding="utf-8") as f:
        f.write(texto)
    return conclusoes


def main(argv):
    if len(argv) != 2:
        print("Uso: python3 analise_golpes.py dados/golpes_exemplo.csv")
        return 1
    caminho_csv = argv[1]
    registros = ler_csv(caminho_csv)
    por_tipo = contar(registros, "tipo")
    por_canal = contar(registros, "canal")
    por_isca = contar(registros, "isca")

    os.makedirs("graficos", exist_ok=True)
    gerar_grafico(por_tipo, "Golpes por tipo", "Tipo de golpe", "graficos/golpes_por_tipo.png")
    gerar_grafico(por_canal, "Golpes por canal", "Canal", "graficos/golpes_por_canal.png")
    gerar_grafico(por_isca, "Golpes por isca", "Isca usada", "graficos/golpes_por_isca.png")
    gerar_relatorio(registros, por_tipo, por_canal, por_isca, "analise.md", caminho_csv)

    print(f"Golpes analisados: {len(registros)}")
    print(f"Por tipo: {dict(por_tipo)}")
    print(f"Por canal: {dict(por_canal)}")
    print(f"Por isca: {dict(por_isca)}")
    print("Gráficos gerados em graficos/ e relatório em analise.md")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
