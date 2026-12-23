"""Camada de banco de dados do sistema de login.

Responsabilidades:
- criar a tabela de usuários no SQLite;
- cadastrar usuários com senha protegida por hash;
- verificar credenciais no login.

As senhas nunca são salvas em texto puro. Cada senha recebe um salt
aleatório e é transformada com PBKDF2-HMAC-SHA256.
"""

import hashlib
import hmac
import os
import re
import sqlite3

CAMINHO_PADRAO = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "sistema_cadastros.db"
)

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
ITERACOES = 200_000


class ErroCadastro(Exception):
    """Erro de validação ou de duplicidade no cadastro."""


def _hash_senha(senha, salt=None):
    if salt is None:
        salt = os.urandom(16)
    derivada = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, ITERACOES
    )
    return salt.hex(), derivada.hex()


class BancoDeDados:
    def __init__(self, caminho=CAMINHO_PADRAO):
        self.caminho = caminho
        self.criar_tabela()

    def _conectar(self):
        conexao = sqlite3.connect(self.caminho)
        conexao.row_factory = sqlite3.Row
        return conexao

    def criar_tabela(self):
        with self._conectar() as conexao:
            conexao.execute(
                """
                CREATE TABLE IF NOT EXISTS usuarios (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    email TEXT NOT NULL UNIQUE,
                    senha_hash TEXT NOT NULL,
                    salt TEXT NOT NULL
                )
                """
            )

    def cadastrar_usuario(self, username, email, senha, confirma_senha):
        username = username.strip()
        email = email.strip().lower()

        if not username or not email or not senha or not confirma_senha:
            raise ErroCadastro("Preencha todos os campos.")
        if len(username) < 4:
            raise ErroCadastro(
                "O nome de usuário deve ter pelo menos 4 caracteres."
            )
        if not EMAIL_RE.match(email):
            raise ErroCadastro("Informe um e-mail válido.")
        if len(senha) < 4:
            raise ErroCadastro(
                "A senha deve ter pelo menos 4 caracteres."
            )
        if senha != confirma_senha:
            raise ErroCadastro("As senhas colocadas não são iguais.")

        salt, senha_hash = _hash_senha(senha)
        try:
            with self._conectar() as conexao:
                conexao.execute(
                    """
                    INSERT INTO usuarios (username, email, senha_hash, salt)
                    VALUES (?, ?, ?, ?)
                    """,
                    (username, email, senha_hash, salt),
                )
        except sqlite3.IntegrityError as erro:
            raise ErroCadastro(
                "Nome de usuário ou e-mail já cadastrado."
            ) from erro
        return username

    def verificar_login(self, username, senha):
        username = username.strip()
        if not username or not senha:
            raise ErroCadastro("Preencha todos os campos.")

        with self._conectar() as conexao:
            usuario = conexao.execute(
                "SELECT username, senha_hash, salt FROM usuarios "
                "WHERE username = ?",
                (username,),
            ).fetchone()

        if usuario is None:
            return None

        _, hash_calculado = _hash_senha(
            senha, salt=bytes.fromhex(usuario["salt"])
        )
        if hmac.compare_digest(hash_calculado, usuario["senha_hash"]):
            return usuario["username"]
        return None
