import sqlite3
import unittest
from unittest.mock import patch

from agent.sqlapp import fazer_login


class FazerLoginSqlappTests(unittest.TestCase):
    def setUp(self):
        self.conexao = sqlite3.connect(":memory:")
        self.conexao.execute(
            "CREATE TABLE usuarios (username TEXT, password TEXT)"
        )
        self.conexao.execute(
            "INSERT INTO usuarios (username, password) VALUES (?, ?)",
            ("aluna", "senha-correta"),
        )

    def test_login_valido(self):
        with patch("agent.sqlapp.sqlite3.connect", return_value=self.conexao):
            self.assertEqual(
                fazer_login("aluna", "senha-correta"), "Acesso Permitido!"
            )

    def test_entrada_com_tentativa_de_injecao_nao_autentica(self):
        with patch("agent.sqlapp.sqlite3.connect", return_value=self.conexao):
            self.assertEqual(
                fazer_login("' OR '1'='1' -- ", "qualquer"), "Acesso Negado."
            )


if __name__ == "__main__":
    unittest.main()
