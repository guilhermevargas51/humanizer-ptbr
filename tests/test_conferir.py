"""Testes do conferidor. Rodar: python -X utf8 -m unittest discover tests"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from conferir import conferir  # noqa: E402

ORIGINAL = 'O art. 14 diz: "O prazo é de 30 dias." A taxa subiu 12% em 2025.'


class Bloqueio(unittest.TestCase):
    def bloq(self, novo, original=ORIGINAL):
        return " / ".join(conferir(novo, original)[0])

    def test_reescrita_fiel_passa(self):
        self.assertEqual(self.bloq('A taxa subiu 12% em 2025. O art. 14 diz: "O prazo é de 30 dias."'), "")

    def test_citacao_alterada(self):
        self.assertIn("citação alterada", self.bloq('O art. 14 diz: "O prazo é de trinta dias." Subiu 12% em 2025. 30'))

    def test_numero_trocado(self):
        r = self.bloq('O art. 14 diz: "O prazo é de 30 dias." A taxa subiu 21% em 2025.')
        self.assertIn("número sumiu: 12", r)
        self.assertIn("não estava no original: 21", r)

    def test_caractere_invisivel(self):
        self.assertIn("invisível", self.bloq("Texto\u200b com marca.", None))

    def test_sobra_de_chatbot(self):
        self.assertIn("chatbot", self.bloq("Ótima pergunta! O prazo mudou.", None))


class Olhar(unittest.TestCase):
    def olhar(self, t):
        return " / ".join(conferir(t)[1])

    def test_sinais_fortes(self):
        for texto, nome in [
            ("Não é apenas rápido, mas também barato.", "não apenas X"),
            ("Vale ressaltar que o prazo mudou.", "aquecimento"),
            ("O utilizador abre o ficheiro.", "português de Portugal"),
            ("O sistema envia o aviso, garantindo mais eficiência.", "gerúndio vazio"),
            ("Sem drama. Sem atalho. Simples assim.", "frases minúsculas"),
        ]:
            with self.subTest(nome):
                self.assertIn(nome, self.olhar(texto))

    def test_um_travessao_so_nao_acusa(self):
        self.assertEqual(self.olhar("Eu ia dizer sim — aí vi o valor do sinal."), "")

    def test_oficial_bloqueia_informal(self):
        bloq, _ = conferir("Oi, a gente manda o documento pra você amanhã!", oficial=True)
        self.assertTrue(any("informal em texto oficial" in b for b in bloq), bloq)

    def test_sem_oficial_informal_passa(self):
        bloq, _ = conferir("Oi, a gente manda o documento pra você amanhã!")
        self.assertEqual(bloq, [])

    def test_oficial_limpo_passa_e_sigla_nao_e_giria(self):
        bloq, _ = conferir("Solicito a Vossa Senhoria cópia do processo remetido ao RS até 10 de março.", oficial=True)
        self.assertEqual(bloq, [])

    def test_dentro_de_citacao_nao_acusa(self):
        self.assertEqual(self.olhar('Ele escreveu: "Vale ressaltar que o utilizador concorda."'), "")


if __name__ == "__main__":
    unittest.main()
