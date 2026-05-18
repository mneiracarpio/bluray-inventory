from db.connection import get_connection

def get_generos():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, nombre FROM bluray.generos ORDER BY nombre")
    rows = cur.fetchall()
    cur.close(); conn.close()
    return rows

def get_all_videos():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT v.id, v.titulo, g.nombre, v.formato, v.anio, v.director, v.ubicacion
        FROM bluray.videos v
        LEFT JOIN bluray.generos g ON g.id = v.genero_id
        WHERE v.activo = TRUE ORDER BY v.titulo
    """)
    rows = cur.fetchall()
    cur.close(); conn.close()
    return rows

def search_videos(titulo="", genero_id=None):
    conn = get_connection()
    cur = conn.cursor()
    query = """
        SELECT v.id, v.titulo, g.nombre, v.formato, v.anio, v.director, v.ubicacion
        FROM bluray.videos v
        LEFT JOIN bluray.generos g ON g.id = v.genero_id
        WHERE v.activo = TRUE
    """
    params = []
    if titulo:
        query += " AND LOWER(v.titulo) LIKE LOWER(%s)"
        params.append(f"%{titulo}%")
    if genero_id:
        query += " AND v.genero_id = %s"
        params.append(genero_id)
    query += " ORDER BY v.titulo"
    cur.execute(query, params)
    rows = cur.fetchall()
    cur.close(); conn.close()
    return rows

def add_video(titulo, genero_id, formato, anio, director, ubicacion):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """INSERT INTO bluray.videos (titulo, genero_id, formato, anio, director, ubicacion)
           VALUES (%s, %s, %s, %s, %s, %s)""",
        (titulo, genero_id or None, formato, anio or None, director, ubicacion)
    )
    conn.commit()
    cur.close(); conn.close()

def delete_video(video_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE bluray.videos SET activo = FALSE WHERE id = %s", (video_id,))
    conn.commit()
    cur.close(); conn.close()