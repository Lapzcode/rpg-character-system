from database.database import conectar

# CRIAÇÃO DE FORMAS

def criar_forma(personagem_id, nome_forma, **campos):
    conexao = conectar()
    cursor = conexao.cursor()

    colunas = []
    valores = []

    campos_permitidos = {

        "forca",
        "vigor",
        "agilidade",
        "destreza",
        "luta",
        "intelecto",
        "prontidao",
        "presenca"

    }

    cursor.execute("""
    
        INSERT INTO formas (personagem_id, nome_forma)
        VALUES (?, ?)
    
    """, (personagem_id, nome_forma))

    forma_id = cursor.lastrowid

    for coluna, valor in campos.items():
        if coluna in campos_permitidos:
            colunas.append(f"{coluna} = ?")
            valores.append(valor)

    if not colunas:
        conexao.commit()
        conexao.close()
        return

    sql = f"""
    
    UPDATE formas
    SET {", ".join(colunas)}
    WHERE id = ?
    
    """

    valores.append(forma_id)

    cursor.execute(sql, valores)

    conexao.commit()
    conexao.close()
    return forma_id

# PESQUISA DE FORMAS

def buscar_formas(personagem_id):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""

        SELECT *
        FROM formas
        WHERE personagem_id = ?
        ORDER BY id ASC

    """,(personagem_id,))

    colunas = [col[0] for col in cursor.description]

    formas = []

    for linha in cursor.fetchall():
        formas.append(dict(zip(colunas, linha)))

    conexao.close()
    return formas

def buscar_forma_ativa(personagem_id):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    
        SELECT * FROM formas
        WHERE personagem_id = ?
        AND forma_ativa = 1
    
    """, (personagem_id,))

    forma = cursor.fetchone()
    forma_dict = dict(forma)

    conexao.close()
    return forma_dict

# MANIPUALÇAO DE FORMAS

def trocar_forma(personagem_id, forma_id):
    conexao = conectar()
    cursor = conexao.cursor()

    # Desativando todas para evitar duplicações
    cursor.execute("""
    
        UPDATE formas
        SET forma_ativa = 0
        WHERE personagem_id = ?
    
    """, (personagem_id,))

    # Ativando a escolhida
    cursor.execute("""
    
        UPDATE formas
        SET forma_ativa = 1
        WHERE id = ?
        AND personagem_id = ?
    
    """, (forma_id, personagem_id))

    conexao.commit()
    conexao.close()