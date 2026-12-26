import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "kit"))
import teste30 as t  # noqa: E402

EX = RAIZ / "kit" / "exemplo"


def roda(*args):
    fora, erro = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(fora), contextlib.redirect_stderr(erro):
        codigo = t.main([str(a) for a in args])
    return codigo, fora.getvalue(), erro.getvalue()


class Teste30(unittest.TestCase):
    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.tmp = Path(self._t.name)

    def tearDown(self):
        self._t.cleanup()

    def arquivo(self, texto):
        f = self.tmp / "x.csv"
        f.write_text(texto, encoding="utf-8")
        return f

    def test_ancora_do_exemplo(self):
        c, fora, _ = roda("ancora", EX / "falhas.csv")
        self.assertEqual(c, 0)
        self.assertTrue(fora.startswith("SUA ÂNCORA: Promete entrega na semana do feriado"))
        self.assertIn("só na sua cabeça", fora)

    def test_ancora_ignora_prejuizo_maior_depois_de_30_dias(self):
        so, outros, depois = t.ancora(t.ler(EX / "falhas.csv", ["falha"]))
        self.assertEqual([i["dia"] for i in so], [6, 12])
        self.assertEqual((len(outros), depois[0]["dia"]), (1, 75))

    def test_sem_ancora(self):
        f = self.arquivo("falha,dia,prejuizo,outra_pessoa_resolve,esta_escrito\nx,2,10,s,s\n")
        self.assertIn("SEM ÂNCORA", roda("ancora", f)[1])

    def test_pontos(self):
        marcas = [t.ponto(l) for l in t.ler(EX / "passos-proposta.csv", ["passo"])]
        self.assertEqual(marcas, ["SIGA", "SIGA", "OLHE", "PARE", "OLHE"])

    def test_entrada_errada_nao_passa(self):
        self.assertEqual(roda("pontos", self.arquivo("passo,chega_ao_cliente,da_para_desfazer\nx,talvez,s\n"))[0], 2)
        self.assertEqual(roda("pontos", self.arquivo("passo\nx\n"))[0], 2)
        self.assertEqual(roda("pontos", self.arquivo("passo,chega_ao_cliente,da_para_desfazer\n"))[0], 2)
        cab = "falha,dia,prejuizo,outra_pessoa_resolve,esta_escrito\n"
        c, _, erro = roda("ancora", self.arquivo(cab + "x,2,R$ 10,n,n\n"))
        self.assertEqual(c, 2)
        self.assertIn("prejuizo", erro)
        self.assertEqual(roda("ancora", self.tmp / "nao-existe.csv")[0], 2)

    def test_antes_recusa_pergunta_e_frase_curta(self):
        for ideia in ("Qual é o melhor preço para cobrar deste cliente aqui?", "Cobrar mais"):
            self.assertEqual(roda("antes", ideia, "--tarefa", "p", "--mudaria", "m", "--pasta", self.tmp)[0], 2)
        self.assertEqual(list(self.tmp.iterdir()), [])

    def test_antes_guarda_sem_sobrescrever(self):
        ideia = "Defendo cobrar mais porque o prazo deles é curto e arriscado"
        for _ in range(2):
            self.assertEqual(roda("antes", ideia, "--tarefa", "p", "--mudaria", "m", "--pasta", self.tmp)[0], 0)
        notas = list(self.tmp.glob("*.md"))
        self.assertEqual(len(notas), 2)
        self.assertIn(ideia, notas[0].read_text(encoding="utf-8"))

    def test_objecoes(self):
        f = self.tmp / "sub" / "o.csv"
        for tema in ("Prazo", "preço", "prazo "):
            self.assertEqual(roda("objecao", "disse, assim", "--tema", tema, "--arquivo", f)[0], 0)
        _, fora, _ = roda("objecoes", f)
        self.assertTrue(fora.startswith("2x  prazo  (2 sem resposta sua)"))
        self.assertIn("“disse, assim”", fora)


if __name__ == "__main__":
    unittest.main()
