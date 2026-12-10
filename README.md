# Projeto 3 — Análise de golpes de Pix e phishing

> **Dados de exemplo fictícios.** Os 15 golpes em `dados/golpes_exemplo.csv`
> foram inventados apenas para demonstrar a análise. Nenhum dado de vítima
> real, nome real ou dado pessoal real é usado aqui.

## O que faz

Lê um CSV de golpes de Pix e phishing e responde: o que mais aparece e
como detectar. Gera:

- `analise.md` — contagens por tipo, canal e isca, 3 conclusões, 5 regras
  de detecção e o que fazer se cair em um golpe.
- `graficos/golpes_por_tipo.png` — golpes por tipo.
- `graficos/golpes_por_canal.png` — golpes por canal.
- `graficos/golpes_por_isca.png` — golpes por isca.

## Como rodar

```bash
python3 analise_golpes.py dados/golpes_exemplo.csv
```

Para usar seus próprios dados (também fictícios ou públicos, nunca dados
de vítimas reais), monte um CSV com as colunas:

```
data,tipo,canal,isca,valor,link
```

## Testes

```bash
python3 test_analise_golpes.py
```

## Resultado com os dados de exemplo

- 15 golpes, 0 duplicados no exemplo.
- Por tipo: falso suporte 3, falso boleto 3, phishing por SMS 3, phishing
  por e-mail 2, falso parente 2, falso emprego 1, QR Code trocado 1.
- Por canal: WhatsApp 6, e-mail 4, SMS 3, ligação 2.
- Isca mais repetida: "conta bloqueada" (3).

## Nota legal

A localização ou o IP de um golpista só pode ser obtida pela polícia,
com ordem judicial. A recuperação passa pelo banco (contestação e MED,
em até 80 dias), pelo boletim de ocorrência e, se preciso, por
reclamação no Banco Central e no Procon. Nunca tente rastrear, invadir
ou expor ninguém por conta própria, e não pague "recuperadores" de Pix.
