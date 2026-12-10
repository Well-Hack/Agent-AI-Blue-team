from contextlib import closing
import hashlib
import hmac
import os
import sqlite3


def gerar_hash_senha(senha: str) -> str:
    """Gera um hash seguro usando scrypt com salt aleatório."""
    salt = os.urandom(16)
    chave = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=16384,
        r=8,
        p=1,
    )
    return f"{salt.hex()}:{chave.hex()}"


def verificar_senha(senha: str, senha_armazenada: str) -> bool:
    """Compara a senha informada com o hash armazenado em tempo constante."""
    try:
        salt_hex, chave_hex = senha_armazenada.split(":", 1)
        salt = bytes.fromhex(salt_hex)
        chave_esperada = bytes.fromhex(chave_hex)
    except ValueError:
        return False

    chave_calculada = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=16384,
        r=8,
        p=1,
    )
    return hmac.compare_digest(chave_calculada, chave_esperada)


def fazer_login(usuario: str, senha: str, db_path: str = "banco_de_dados.db") -> bool:
    """Autentica o usuário usando query parametrizada e verificação por hash."""
    if not usuario or not senha:
        return False

    with closing(sqlite3.connect(db_path)) as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT senha_hash FROM usuarios WHERE username = ?",
            (usuario,),
        )
        resultado = cursor.fetchone()

    if not resultado:
        return False

    return verificar_senha(senha, resultado[0])
