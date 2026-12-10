"""Testes do projeto 3 — análise de golpes de Pix e phishing.

Rode com:
    python3 test_analise_golpes.py
"""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import analise_golpes

EXEMPLO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados", "golpes_exemplo.csv")


class TestAnaliseGolpes(unittest.TestCase):
    def test_ler_csv_exemplo_tem_15_golpes(self):
        registros = analise_golpes.ler_csv(EXEMPLO)
        self.assertEqual(len(registros), 15)

    def test_contagem_por_tipo(self):
        registros = analise_golpes.ler_csv(EXEMPLO)
        por_tipo = analise_golpes.contar(registros, "tipo")
        self.assertEqual(por_tipo["falso suporte"], 3)
        self.assertEqual(por_tipo["falso boleto"], 3)
        self.assertEqual(por_tipo["phishing por SMS"], 3)
        self.assertEqual(por_tipo["phishing por e-mail"], 2)
        self.assertEqual(por_tipo["falso parente"], 2)
        self.assertEqual(por_tipo["falso emprego"], 1)
        self.assertEqual(por_tipo["QR Code trocado"], 1)

    def test_contagem_por_canal(self):
        registros = analise_golpes.ler_csv(EXEMPLO)
        por_canal = analise_golpes.contar(registros, "canal")
        self.assertEqual(por_canal["WhatsApp"], 6)
        self.assertEqual(por_canal["e-mail"], 4)
        self.assertEqual(por_canal["SMS"], 3)
        self.assertEqual(por_canal["ligação"], 2)

    def test_contagem_por_isca(self):
        registros = analise_golpes.ler_csv(EXEMPLO)
        por_isca = analise_golpes.contar(registros, "isca")
        self.assertEqual(por_isca["conta bloqueada"], 3)
        self.assertEqual(por_isca["link de atualização cadastral"], 2)
        self.assertEqual(por_isca["atualização cadastral"], 1)
        self.assertEqual(por_isca["parente pedindo dinheiro urgente"], 2)
        self.assertEqual(sum(por_isca.values()), 15)

    def test_valor_total(self):
        registros = analise_golpes.ler_csv(EXEMPLO)
        self.assertAlmostEqual(analise_golpes.valor_total(registros), 15460.00)

    def test_topos_com_empate(self):
        self.assertEqual(analise_golpes._topos({"a": 3, "b": 3, "c": 1}), ["a", "b"])

    def test_colunas_erradas_levantam_erro(self):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8") as f:
            f.write("data,tipo\n2026-01-01,falso suporte\n")
            caminho = f.name
        try:
            with self.assertRaises(ValueError):
                analise_golpes.ler_csv(caminho)
        finally:
            os.unlink(caminho)

    def test_relatorio_tem_conclusoes_regras_e_nota_legal(self):
        registros = analise_golpes.ler_csv(EXEMPLO)
        with tempfile.TemporaryDirectory() as tmp:
            saida = os.path.join(tmp, "analise.md")
            analise_golpes.gerar_relatorio(
                registros,
                analise_golpes.contar(registros, "tipo"),
                analise_golpes.contar(registros, "canal"),
                analise_golpes.contar(registros, "isca"),
                saida,
                EXEMPLO,
            )
            with open(saida, encoding="utf-8") as f:
                texto = f.read()
        self.assertIn("3 conclusões", texto)
        self.assertIn("5 regras para detectar o golpe", texto)
        self.assertIn("MED", texto)
        self.assertIn("80 dias", texto)
        self.assertIn("ordem judicial", texto)
        self.assertIn("Dados de exemplo fictícios", texto)
        self.assertIn("WhatsApp", texto)

    def test_grafico_cria_arquivo_png(self):
        with tempfile.TemporaryDirectory() as tmp:
            saida = os.path.join(tmp, "grafico.png")
            analise_golpes.gerar_grafico({"a": 2, "b": 1}, "Título", "Eixo", saida)
            self.assertTrue(os.path.exists(saida))
            self.assertGreater(os.path.getsize(saida), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
