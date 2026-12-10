# Análise de golpes de Pix e phishing

> **Dados de exemplo fictícios.** Os 15 golpes analisados foram inventados
> apenas para demonstrar a análise. Nenhum dado de vítima real foi usado.

- Golpes analisados: 15
- Valor total dos golpes de exemplo: R$ 15.460,00
- Fonte dos dados: `dados/golpes_exemplo.csv`

## Golpes por tipo

| Categoria | Quantidade |
| --- | --- |
| falso boleto | 3 |
| falso suporte | 3 |
| phishing por SMS | 3 |
| falso parente | 2 |
| phishing por e-mail | 2 |
| QR Code trocado | 1 |
| falso emprego | 1 |

## Golpes por canal

| Categoria | Quantidade |
| --- | --- |
| WhatsApp | 6 |
| e-mail | 4 |
| SMS | 3 |
| ligação | 2 |

## Golpes por isca

| Categoria | Quantidade |
| --- | --- |
| conta bloqueada | 3 |
| boleto com desconto | 2 |
| fatura vencida | 2 |
| link de atualização cadastral | 2 |
| parente pedindo dinheiro urgente | 2 |
| QR Code trocado no caixa | 1 |
| atualização cadastral | 1 |
| prêmio / sorteio | 1 |
| vaga com salário alto | 1 |

## 3 conclusões

1. Os golpes mais frequentes no exemplo são falso boleto, falso suporte, phishing por SMS, com 3 casos cada — nenhum tipo domina sozinho, então a defesa precisa cobrir vários golpes ao mesmo tempo.
2. O canal mais usado é o WhatsApp (6 de 15 casos), seguido por e-mail e SMS. Isso mostra que o golpe quase sempre chega por uma mensagem que parece comum, não por invasão técnica.
3. A isca que mais se repete é conta bloqueada, com 3 casos: o golpista cria pressa e medo (conta bloqueada, cadastro desatualizado) para a vítima agir sem conferir.

## 5 regras para detectar o golpe

1. Pressa + Pix: quem pede transferência urgente, dizendo que a conta vai ser bloqueada ou que um parente está em apuros, quase sempre é golpe. Pare e confirme por outro canal.
2. Banco nunca pede senha, código ou Pix por telefone, WhatsApp ou e-mail. Ligação ou mensagem pedindo isso é golpe.
3. Confira o boleto antes de pagar: beneficiário, valor e código de barras. Desconto grande em boleto enviado por e-mail ou WhatsApp é sinal de alerta.
4. Não clique em links de atualização cadastral, fatura vencida ou prêmio recebidos por SMS ou e-mail. Abra o app oficial do banco ou da empresa.
5. QR Code trocado: antes de pagar no caixa ou na maquininha, confira na tela se o valor e o recebedor são os esperados.

## O que fazer se cair em um golpe

1. Ligue para o seu banco na hora, pelo app ou telefone, conteste a transação e peça o MED (Mecanismo Especial de Devolução do Pix). O pedido pode ser feito em até 80 dias, mas quanto antes, maior a chance de o dinheiro ainda estar na conta do golpista.
2. Faça um boletim de ocorrência online, na delegacia virtual do seu estado, e guarde o número.
3. Junte as provas: comprovante do Pix, prints da conversa, chave Pix usada e dados de quem recebeu.
4. Se o banco negar a devolução, reclame no Banco Central e no Procon.

## Nota legal

A localização ou o IP de um golpista só pode ser obtida pela polícia,
com ordem judicial. Não tente rastrear, invadir ou expor ninguém por
conta própria, e não pague nenhum "recuperador" de Pix — quase sempre
é outro golpe. A recuperação passa pelo banco (contestação e MED),
pelo boletim de ocorrência e, se preciso, por reclamação no Banco
Central e no Procon.
