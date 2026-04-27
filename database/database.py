import os
import sqlite3

DATABASE_NAME = "instance/database.db"

def conectar():
    os.makedirs("instance", exist_ok=True)
    conexao = sqlite3.connect(DATABASE_NAME)

    conexao.row_factory = sqlite3.Row
    conexao.execute("PRAGMA foreign_keys = ON")

    return conexao

def init_db():
    conexao = conectar()
    cursor = conexao.cursor()

    # TABELA USUARIOS
    cursor.execute("""

        CREATE TABLE IF NOT EXISTS usuarios (
        
            id INTEGER PRIMARY KEY,
            nome_usuario TEXT UNIQUE NOT NULL,
            senha_hash TEXT NOT NULL
        
        )    

    """)

    # TABELA CAMPANHAS
    cursor.execute("""
    
        CREATE TABLE IF NOT EXISTS campanhas (
        
            id INTEGER PRIMARY KEY,
            nome_campanha TEXT NOT NULL,
            codigo_campanha TEXT UNIQUE NOT NULL,
            mestre_id INTEGER NOT NULL,

            FOREIGN KEY (mestre_id) REFERENCES usuarios(id) ON DELETE CASCADE
        
        )
    
    """)

    # TABELA PERSONAGEM
    cursor.execute("""
    
        CREATE TABLE IF NOT EXISTS personagem (
        
            id INTEGER PRIMARY KEY,
            usuario_id INTEGER NOT NULL,
            campanha_id INTEGER NOT NULL,

            nome_personagem TEXT,
            apelido_personagem TEXT,
            conceito_personagem TEXT,
            origem_personagem TEXT,
            nivel_poder INTEGER,
            pontos_poder_usados INTEGER DEFAULT 0,
            pontos_poder_atuais INTEGER,

            vida_percentual REAL DEFAULT 1.0,
            sanidade_percentual REAL DEFAULT 1.0,
            iniciativa_atual INTEGER,
            resistencia INTEGER DEFAULT 0,

            FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE,
            FOREIGN KEY (campanha_id) REFERENCES campanhas(id)
        
        )

    """)

    # TABELA FORMAS
    cursor.execute("""
    
        CREATE TABLE IF NOT EXISTS formas (
        
            id INTEGER PRIMARY KEY,
            personagem_id INTEGER NOT NULL,
            nome_forma TEXT NOT NULL,
            forma_ativa INTEGER DEFAULT 0,

            forca INTEGER DEFAULT 10,
            vigor INTEGER DEFAULT 10,
            agilidade INTEGER DEFAULT 10,
            destreza INTEGER DEFAULT 10,
            luta INTEGER DEFAULT 10,
            intelecto INTEGER DEFAULT 10,
            prontidao INTEGER DEFAULT 10,
            presenca INTEGER DEFAULT 10,

            FOREIGN KEY (personagem_id) REFERENCES personagem(id) ON DELETE CASCADE
        
        )
    
    """)

    # REGRAS (INDEX) FORMAS
    cursor.execute("""
    
        CREATE UNIQUE INDEX IF NOT EXISTS idx_uma_forma_ativa
        ON formas(personagem_id)
        WHERE forma_ativa = 1;
    
    """)

    cursor.execute("""
    
        CREATE UNIQUE INDEX IF NOT EXISTS idx_nome_formas
        ON formas(personagem_id, nome_forma);
    
    """)

    conexao.commit()
    conexao.close()