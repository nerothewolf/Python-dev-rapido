import sqlite3
import os

# Define o nome do arquivo do banco de dados
DB_NAME = "sistema_alunos.db"

def conectar():
    """
    Cria uma conexão com o banco de dados.
    """
    conn = sqlite3.connect(DB_NAME)
    # Habilita o suporte a chaves estrangeiras
    conn.execute("PRAGMA foreign_keys = ON")
    # Define o row_factory para que os resultados venham como dicionários
    conn.row_factory = sqlite3.Row
    return conn

def criar_tabelas():
    """
    Cria a estrutura de tabelas no banco de dados
    baseado no seu modelo de imagem.
    """
    try:
        conn = conectar()
        cursor = conn.cursor()

        # --- Tabela ALUNO ---
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS ALUNO (
            MATRICULA TEXT PRIMARY KEY,
            NOME TEXT NOT NULL,
            DT_NASCIMENTO TEXT
        );
        """)

        # --- Tabela DISCIPLINA ---
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS DISCIPLINA (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            NOME TEXT NOT NULL UNIQUE,
            TURNO TEXT,
            SALA TEXT,
            PROFESSOR TEXT
        );
        """)

        # --- Tabela NOTA ---
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS NOTA (
            VALOR REAL NOT NULL,
            MATRICULA TEXT NOT NULL,
            DISCIPLINA_ID INTEGER NOT NULL,
            
            FOREIGN KEY (MATRICULA) 
                REFERENCES ALUNO (MATRICULA) 
                ON DELETE CASCADE,
            
            FOREIGN KEY (DISCIPLINA_ID) 
                REFERENCES DISCIPLINA (ID) 
                ON DELETE CASCADE,
            
            -- Chave Primária Composta:
            -- Um aluno só pode ter uma nota por disciplina.
            PRIMARY KEY (MATRICULA, DISCIPLINA_ID)
        );
        """)
        
        conn.commit()
    except sqlite3.Error as e:
        print(f"Erro ao criar tabelas: {e}")
    finally:
        if conn:
            conn.close()

# ===================================================================
# FUNÇÕES CRUD: Manter Aluno
# ===================================================================

def adicionar_aluno(matricula, nome, dt_nascimento):
    """(Create) Adiciona um novo aluno."""
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO ALUNO (MATRICULA, NOME, DT_NASCIMENTO) VALUES (?, ?, ?)",
            (matricula, nome, dt_nascimento)
        )
        conn.commit()
    except sqlite3.Error as e:
        print(f"Erro ao adicionar aluno: {e}")
    finally:
        if conn:
            conn.close()

def listar_alunos():
    """(Read) Retorna uma lista de todos os alunos."""
    alunos = []
    conn = None
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM ALUNO ORDER BY NOME")
        alunos = cursor.fetchall()
    except sqlite3.Error as e:
        print(f"Erro ao listar alunos: {e}")
    finally:
        if conn:
            conn.close()
    return alunos

def atualizar_aluno(matricula, nome, dt_nascimento):
    """(Update) Atualiza os dados de um aluno (usa a MATRICULA como ID)."""
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE ALUNO SET NOME = ?, DT_NASCIMENTO = ? WHERE MATRICULA = ?",
            (nome, dt_nascimento, matricula)
        )
        conn.commit()
    except sqlite3.Error as e:
        print(f"Erro ao atualizar aluno: {e}")
    finally:
        if conn:
            conn.close()

def deletar_aluno(matricula):
    """(Delete) Deleta um aluno pela MATRICULA."""
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM ALUNO WHERE MATRICULA = ?", (matricula,))
        conn.commit()
    except sqlite3.Error as e:
        print(f"Erro ao deletar aluno: {e}")
    finally:
        if conn:
            conn.close()

# ===================================================================
# FUNÇÕES CRUD: Manter Disciplina
# ===================================================================

def adicionar_disciplina(nome, turno, sala, professor):
    """(Create) Adiciona uma nova disciplina."""
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO DISCIPLINA (NOME, TURNO, SALA, PROFESSOR) VALUES (?, ?, ?, ?)",
            (nome, turno, sala, professor)
        )
        conn.commit()
    except sqlite3.Error as e:
        print(f"Erro ao adicionar disciplina: {e}")
    finally:
        if conn:
            conn.close()

def listar_disciplinas():
    """(Read) Retorna uma lista de todas as disciplinas."""
    disciplinas = []
    conn = None
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM DISCIPLINA ORDER BY NOME")
        disciplinas = cursor.fetchall()
    except sqlite3.Error as e:
        print(f"Erro ao listar disciplinas: {e}")
    finally:
        if conn:
            conn.close()
    return disciplinas

def atualizar_disciplina(id, nome, turno, sala, professor):
    """(Update) Atualiza os dados de uma disciplina."""
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE DISCIPLINA SET NOME = ?, TURNO = ?, SALA = ?, PROFESSOR = ? WHERE ID = ?",
            (nome, turno, sala, professor, id)
        )
        conn.commit()
    except sqlite3.Error as e:
        print(f"Erro ao atualizar disciplina: {e}")
    finally:
        if conn:
            conn.close()

def deletar_disciplina(id):
    """(Delete) Deleta uma disciplina pelo ID."""
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM DISCIPLINA WHERE ID = ?", (id,))
        conn.commit()
    except sqlite3.Error as e:
        print(f"Erro ao deletar disciplina: {e}")
    finally:
        if conn:
            conn.close()

# ===================================================================
# FUNÇÕES CRUD: Manter Nota
# ===================================================================

def lancar_nota(matricula, disciplina_id, valor):
    """(Create) Lança uma nova nota."""
    try:
        conn = conectar()
        cursor = conn.cursor()
        # Usa REPLACE para funcionar como "INSERT OR UPDATE"
        # Se a nota já existir, ela é atualizada. Se não, é criada.
        cursor.execute(
            "REPLACE INTO NOTA (MATRICULA, DISCIPLINA_ID, VALOR) VALUES (?, ?, ?)",
            (matricula, disciplina_id, valor)
        )
        conn.commit()
    except sqlite3.Error as e:
        print(f"Erro ao lançar nota: {e}")
    finally:
        if conn:
            conn.close()

def listar_notas_geral():
    """(Read) Lista todas as notas com nomes de alunos e disciplinas."""
    notas = []
    conn = None
    try:
        conn = conectar()
        cursor = conn.cursor()
        sql = """
        SELECT
            A.NOME AS nome_aluno,
            D.NOME AS nome_disciplina,
            N.VALOR,
            N.MATRICULA,        -- Incluído para referência
            N.DISCIPLINA_ID     -- Incluído para referência
        FROM NOTA AS N
        JOIN ALUNO AS A ON N.MATRICULA = A.MATRICULA
        JOIN DISCIPLINA AS D ON N.DISCIPLINA_ID = D.ID
        ORDER BY A.NOME, D.NOME;
        """
        cursor.execute(sql)
        notas = cursor.fetchall()
    except sqlite3.Error as e:
        print(f"Erro ao listar notas: {e}")
    finally:
        if conn:
            conn.close()
    return notas

def deletar_nota(matricula, disciplina_id):
    """(Delete) Deleta uma nota pela chave composta."""
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM NOTA WHERE MATRICULA = ? AND DISCIPLINA_ID = ?", 
            (matricula, disciplina_id)
        )
        conn.commit()
    except sqlite3.Error as e:
        print(f"Erro ao deletar nota: {e}")
    finally:
        if conn:
            conn.close()

# ===================================================================
# Bloco de execução principal (para testes)
# ===================================================================

if __name__ == "__main__":
    # 1. Verifica se o banco de dados já existe
    db_existe = os.path.exists(DB_NAME)
    
    # 2. Cria as tabelas (ele só cria se não existirem)
    print(f"Criando/verificando tabelas em '{DB_NAME}'...")
    criar_tabelas()
    
    if not db_existe:
        print("Banco de dados novo criado. Adicionando dados de exemplo...")
        # Adiciona dados de exemplo
        adicionar_aluno("202303061528", "Fernando Falcao", "1996-10-25")
        adicionar_aluno("202565859674", "Ciclana da Silva", "2004-10-20")
        
        adicionar_disciplina("Banco de Dados", "Noite", "B-201", "Prof. Silva")
        adicionar_disciplina("Programação Python", "Noite", "B-105", "Prof. Costa")
        print("Dados de exemplo adicionados.")
    else:
        print("Banco de dados já existente. Tabelas verificadas.")
        
    # Teste de listagem
    print("\n--- Alunos Cadastrados ---")
    alunos = listar_alunos()
    for aluno in alunos:
        print(f"- Matrícula: {aluno['MATRICULA']}, Nome: {aluno['NOME']}")