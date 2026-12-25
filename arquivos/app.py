import logging
import sqlite3

# Caminho do arquivo SQLite usado para validar as credenciais.
DB_PATH = "banco_de_dados.db"
# Logger do módulo para registrar falhas sem expor detalhes ao usuário.
logger = logging.getLogger(__name__)


def fazer_login(usuario, senha):
    """Valida usuário e senha e retorna o resultado do acesso."""
    # Confere os tipos antes de usar os valores na consulta ao banco.
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    # Conecta ao SQLite e procura uma linha com as credenciais informadas.
    try:
        conexao = sqlite3.connect(DB_PATH)
        try:
            # Usa parâmetros separados para tratar os dados como valores, não como SQL.
            resultado = conexao.execute(
                "SELECT 1 FROM usuarios "
                "WHERE username = ? AND password = ? LIMIT 1",
                (usuario, senha),
            ).fetchone()
        finally:
            # Fecha a conexão mesmo se a consulta falhar.
            conexao.close()
    except sqlite3.Error:
        # Não exponha detalhes do banco nem credenciais ao cliente.
        logger.exception("Falha ao consultar autenticação")
        return "Acesso Negado."

    # Converte a existência de um resultado em uma resposta simples ao chamador.
    return "Acesso Permitido!" if resultado else "Acesso Negado."
