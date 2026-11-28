from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from typing import Any, Optional
import pandas as pd
import dotenv
import os


def get_connection() -> Engine:
    """Busca as credenciais e retorna o motor de conexão."""
    func_name = "get_connection"
    try:
        print(f"[{func_name}] INICIANDO: Carregando variáveis de ambiente...")
        dotenv.load_dotenv()
        porta: str = os.getenv("PORTA_PADRAO", "")
        senha: str = os.getenv("SENHA", "")
        nome_banco: str = os.getenv("NOME_BANCO", "")

        string_conexao: str = f'postgresql+psycopg2://postgres:{senha}@localhost:{porta}/{nome_banco}?client_encoding=utf8'
        engine: Engine = create_engine(string_conexao)
        print(f"[{func_name}] SUCESSO: Motor de conexão criado.")
        return engine
    except Exception as e:
        print(f"[{func_name}] ERRO FATAL: Falha ao estabelecer conexão. Detalhes: {e}")
        raise


def gerar_dataframe(caminho_arquivo: str, formato: str = 'csv') -> Optional[pd.DataFrame]:
    """Lê um arquivo (CSV ou Excel) e retorna um DataFrame do Pandas."""
    func_name = "gerar_dataframe"
    try:
        print(f"[{func_name}] INICIANDO: Lendo {caminho_arquivo} (formato: {formato})...")
        if formato == 'csv':
            try:
                df: pd.DataFrame = pd.read_csv(caminho_arquivo, encoding='utf-8')
            except UnicodeDecodeError:
                print(f"[{func_name}] AVISO: Erro de encoding utf-8. Alternando para 'latin-1'...")
                df: pd.DataFrame = pd.read_csv(caminho_arquivo, encoding='latin-1')
        elif formato == 'excel':
            df: pd.DataFrame = pd.read_excel(caminho_arquivo)
        else:
            print(f"[{func_name}] ERRO: Formato '{formato}' não suportado.")
            return None

        print(f"[{func_name}] SUCESSO: DataFrame gerado com {len(df)} linhas e {len(df.columns)} colunas.")
        return df
    except FileNotFoundError:
        print(f"[{func_name}] ERRO: Arquivo não encontrado no caminho especificado.")
        return None
    except Exception as e:
        print(f"[{func_name}] ERRO: Falha ao gerar DataFrame. Detalhes: {e}")
        return None


def inserir_ou_atualizar(df: pd.DataFrame, schema: str, nome_tabela: str, chaves_primarias: List[str]) -> None:
    """Faz o UPSERT real: Insere novos dados ou atualiza os existentes baseados nas chaves primárias."""
    func_name = "inserir_ou_atualizar"
    if df is None or df.empty:
        print(f"[{func_name}] AVISO: DataFrame vazio ou inválido. Nenhuma ação realizada.")
        return

    try:
        print(f"[{func_name}] INICIANDO: Processo de UPSERT em {schema}.{nome_tabela}...")
        engine: Engine = get_connection()
        tabela_temp = f"{nome_tabela}_temp_stage"

        # 1. Envia os dados para uma tabela temporária no mesmo schema
        df.to_sql(tabela_temp, con=engine, schema=schema, if_exists='replace', index=False)

        # 2. Monta as colunas que precisam ser atualizadas (todas exceto as chaves primárias)
        colunas_todas = list(df.columns)
        colunas_update = [f'"{col}" = EXCLUDED."{col}"' for col in colunas_todas if col not in chaves_primarias]

        colunas_formatadas = ", ".join([f'"{col}"' for col in colunas_todas])
        chaves_formatadas = ", ".join([f'"{col}"' for col in chaves_primarias])
        updates_formatados = ", ".join(colunas_update)

        # 3. Constrói a query de UPSERT nativa do PostgreSQL
        if colunas_update:
            query = f"""
                INSERT INTO {schema}.{nome_tabela} ({colunas_formatadas})
                SELECT {colunas_formatadas} FROM {schema}.{tabela_temp}
                ON CONFLICT ({chaves_formatadas}) 
                DO UPDATE SET {updates_formatados};
            """
        else:
            query = f"""
                INSERT INTO {schema}.{nome_tabela} ({colunas_formatadas})
                SELECT {colunas_formatadas} FROM {schema}.{tabela_temp}
                ON CONFLICT ({chaves_formatadas}) DO NOTHING;
            """

        # 4. Executa o Upsert e limpa a tabela temporária em uma transação segura
        with engine.begin() as conexao:
            conexao.execute(text(query))
            conexao.execute(text(f"DROP TABLE {schema}.{tabela_temp};"))

        print(f"[{func_name}] SUCESSO: Processo de UPSERT concluído para {len(df)} registros.")

    except Exception as e:
        print(f"[{func_name}] ERRO: Falha durante o UPSERT. Detalhes: {e}")


def consulta_tabela(nome_tabela: str) -> Optional[pd.DataFrame]:
    """Traz os dados do banco direto para um DataFrame, prontos para análise."""
    func_name = "consulta_tabela"
    try:
        print(f"[{func_name}] INICIANDO: Consultando tabela '{nome_tabela}'...")
        engine: Engine = get_connection()
        query: str = f"SELECT * FROM {nome_tabela};"
        df: pd.DataFrame = pd.read_sql(query, con=engine)
        print(f"[{func_name}] SUCESSO: Leitura concluída. {len(df)} registros retornados.")
        return df
    except Exception as e:
        print(f"[{func_name}] ERRO: Falha ao consultar a tabela '{nome_tabela}'. Detalhes: {e}")
        return None


def atualizar_registro(nome_tabela: str, coluna_alvo: str, novo_valor: Any, coluna_filtro: str,
                       valor_filtro: Any) -> None:
    """Atualiza um valor específico usando comandos SQL diretos e seguros."""
    func_name = "atualizar_registro"
    try:
        print(
            f"[{func_name}] INICIANDO: Atualizando '{coluna_alvo}' em '{nome_tabela}' onde '{coluna_filtro}' = '{valor_filtro}'...")
        engine: Engine = get_connection()
        query = text(f"""
            UPDATE {nome_tabela} 
            SET {coluna_alvo} = :novo_valor 
            WHERE {coluna_filtro} = :valor_filtro
        """)
        with engine.begin() as conexao:
            resultado = conexao.execute(query, {"novo_valor": novo_valor, "valor_filtro": valor_filtro})
            print(f"[{func_name}] SUCESSO: {resultado.rowcount} linha(s) atualizada(s).")
    except Exception as e:
        print(f"[{func_name}] ERRO: Falha ao atualizar o registro. Detalhes: {e}")


def deletar_registro(nome_tabela: str, coluna_filtro: str, valor_filtro: Any) -> None:
    """Remove registros do banco com base em uma condição."""
    func_name = "deletar_registro"
    try:
        print(f"[{func_name}] INICIANDO: Deletando de '{nome_tabela}' onde '{coluna_filtro}' = '{valor_filtro}'...")
        engine: Engine = get_connection()
        query = text(f"""
            DELETE FROM {nome_tabela} 
            WHERE {coluna_filtro} = :valor_filtro
        """)
        with engine.begin() as conexao:
            resultado = conexao.execute(query, {"valor_filtro": valor_filtro})
            print(f"[{func_name}] SUCESSO: {resultado.rowcount} linha(s) removida(s).")
    except Exception as e:
        print(f"[{func_name}] ERRO: Falha ao deletar o registro. Detalhes: {e}")


if __name__ == "__main__":
    tabela = "tbl_filmes"
    esquema = "esq_entreterimento"
    caminho_arq = r"C:\Users\CintraMan\Downloads\Filmes - DATABASE .csv"

    # 1. Isola a geração do DataFrame (o senhor agora pode tratá-lo se quiser)
    df_dados = gerar_dataframe(caminho_arq, formato='csv')

    # 2. Faz a carga com Upsert (Exemplo: considera a coluna 'Name' como chave única para não duplicar filmes)
    # Se o nome do filme já existir, ele atualiza as outras colunas (Ano, Diretor). Se não existir, ele insere.
    inserir_ou_atualizar(df_dados, schema=esquema, nome_tabela=tabela, chaves_primarias=['Name'])