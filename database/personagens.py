from database.database import conectar

from database import formas
from rules.atributos import listar_mods, calcular_vidaMax

# ---------- TESTES ----------

def criar_testes():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id FROM usuarios WHERE nome_usuario = ?
""", ("teste_user",))
    
    if cursor.fetchone():
        conexao.close()
        return

    cursor.execute("""

        INSERT INTO usuarios (nome_usuario, senha_hash)
        VALUES (?, ?)

    """, ("teste_user", "hash_fake"))

    usuario_id = cursor.lastrowid

    cursor.execute("""

        INSERT INTO campanhas (nome_campanha, codigo_campanha, mestre_id)
        VALUES (?, ?, ?)

    """, ("Campanha Teste", "ABC123", usuario_id))

    campanha_id = cursor.lastrowid

    conexao.commit()
    conexao.close()

    personagem_id = criar_personagem(usuario_id, campanha_id, 6)

    forma1_id = formas.criar_forma(
        personagem_id,
        "Base",
        vigor = 14,
        forca = 12,
        agilidade = 10
    )

    forma2_id = formas.criar_forma(
        personagem_id,
        "Ataque",
        vigor = 10,
        forca = 16,
        agilidade = 12
    )

    formas.trocar_forma(personagem_id, forma1_id)

    return personagem_id

# MANIPULAÇÃO DE PERSONAGENS

def criar_personagem(usuario_id, campanha_id, nivel_poder):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    
        INSERT INTO personagem (usuario_id, campanha_id, nivel_poder)
        VALUES (?, ?, ?)
    
    """, (usuario_id, campanha_id, nivel_poder))

    personagem_id = cursor.lastrowid

    conexao.commit()
    conexao.close()

    return personagem_id

def buscar_personagens(usuario_id):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    
        SELECT * FROM personagem
        WHERE usuario_id = ?
    
    """, (usuario_id,))

    resultado = cursor.fetchall()

    conexao.close()
    return resultado

def buscar_personagem_id(personagem_id):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    
        SELECT * FROM personagem
        WHERE id = ?
    
    """, (personagem_id,))

    personagem = cursor.fetchone()
    
    conexao.close()
    return personagem

def deletar_personagem(personagem_id):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    
        DELETE FROM personagem
        WHERE id = ?
    
    """, (personagem_id,))

    conexao.commit()
    conexao.close()

# MANIPULAÇÃO DE ATRIBUTOS BASE DE PERSONAGENS

def atualizar_personagem(personagem_id, **campos):

    if not campos:
        return

    conexao = conectar()
    cursor = conexao.cursor()

    colunas = []
    valores = []

    campos_bloqueados = {

        "id",
        "usuario_id",
        "campanha_id",
        "vida_percentual",
        "sanidade_percentual"

    }

    for coluna, valor in campos.items():
        if coluna not in campos_bloqueados:
            colunas.append(f"{coluna} = ?")
            valores.append(valor)

    if not colunas:
        return

    sql = f"""
    
    UPDATE personagem
    SET {', '.join(colunas)}
    WHERE id = ?
    
    """

    # Valor do id adicionado por último, após o loop.
    valores.append(personagem_id)

    cursor.execute(sql, valores)

    conexao.commit()
    conexao.close()

# MANIPULAÇÃO DE DADOS DE PERSONAGENS

def atualizar_vida(personagem_id, novo_percentual):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    
        UPDATE personagem
        SET vida_percentual = ?
        WHERE id = ?
    
    """, (novo_percentual, personagem_id))

    conexao.commit()
    conexao.close()

def atualizar_sanidade(personagem_id, novo_percentual):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
    
        UPDATE personagem
        SET sanidade_percentual = ?
        WHERE id = ?
    
    """, (novo_percentual, personagem_id))

    conexao.commit()
    conexao.close()

def carregar_personagem(personagem_id):

    personagem_row = buscar_personagem_id(personagem_id)
    personagem = dict(personagem_row)

    formas_lista = formas.buscar_formas(personagem_id)
    forma = formas.buscar_forma_ativa(personagem_id)

    for f in formas_lista:
        f["vidaMax"] = calcular_vidaMax(
            f["vigor"],
            personagem["nivel_poder"]
        )

    mods = listar_mods(forma)

    vidaMax = calcular_vidaMax(
        forma["vigor"],
        personagem["nivel_poder"]
    )

    return {

        "personagem": personagem,
        "formas": formas_lista,
        "forma": forma,
        "modificadores": mods,
        "vidaMax": vidaMax

    }