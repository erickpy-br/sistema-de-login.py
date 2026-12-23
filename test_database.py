import os
import sqlite3
import tempfile
import unittest

from database import BancoDeDados, ErroCadastro


class TestBancoDeDados(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.caminho = os.path.join(self.tmp.name, "teste.db")
        self.banco = BancoDeDados(self.caminho)

    def tearDown(self):
        self.tmp.cleanup()

    def test_cadastro_e_login(self):
        self.banco.cadastrar_usuario(
            "erick", "erick@email.com", "1234", "1234"
        )
        self.assertEqual(
            self.banco.verificar_login("erick", "1234"), "erick"
        )

    def test_senha_errada(self):
        self.banco.cadastrar_usuario(
            "erick", "erick@email.com", "1234", "1234"
        )
        self.assertIsNone(self.banco.verificar_login("erick", "9999"))

    def test_usuario_inexistente(self):
        self.assertIsNone(self.banco.verificar_login("ninguem", "1234"))

    def test_campos_vazios(self):
        with self.assertRaises(ErroCadastro):
            self.banco.cadastrar_usuario("", "", "", "")

    def test_senhas_diferentes(self):
        with self.assertRaises(ErroCadastro):
            self.banco.cadastrar_usuario(
                "erick", "erick@email.com", "1234", "4321"
            )

    def test_email_invalido(self):
        with self.assertRaises(ErroCadastro):
            self.banco.cadastrar_usuario(
                "erick", "erick-sem-arroba", "1234", "1234"
            )

    def test_usuario_duplicado(self):
        self.banco.cadastrar_usuario(
            "erick", "erick@email.com", "1234", "1234"
        )
        with self.assertRaises(ErroCadastro):
            self.banco.cadastrar_usuario(
                "erick", "outro@email.com", "1234", "1234"
            )

    def test_senha_nao_fica_em_texto_puro(self):
        self.banco.cadastrar_usuario(
            "erick", "erick@email.com", "minha-senha", "minha-senha"
        )
        with sqlite3.connect(self.caminho) as conexao:
            linha = conexao.execute(
                "SELECT senha_hash, salt FROM usuarios"
            ).fetchone()
        self.assertNotIn("minha-senha", linha[0])
        self.assertTrue(linha[1])


if __name__ == "__main__":
    unittest.main()
