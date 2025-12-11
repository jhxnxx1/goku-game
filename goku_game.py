import sqlite3
import os

# ========================================================
# FUNCIÓN PARA CREAR LA BASE DE DATOS
# ========================================================

def crear_base():
    if os.path.exists("dragonball.db"):
        return  # Ya existe, no la volvemos a crear

    conn = sqlite3.connect("dragonball.db")
    cursor = conn.cursor()

    # TABLAS
    cursor.execute("""
        CREATE TABLE Personajes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            universo TEXT
        );
    """)

    cursor.execute("""
        CREATE TABLE Lugares (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT
        );
    """)

    cursor.execute("""
        CREATE TABLE Pistas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descripcion TEXT,
            personaje_id INTEGER,
            lugar_id INTEGER,
            es_verdadera INTEGER,
            FOREIGN KEY (personaje_id) REFERENCES Personajes(id),
            FOREIGN KEY (lugar_id) REFERENCES Lugares(id)
        );
    """)

    cursor.execute("""
        CREATE TABLE Culpables (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            personaje_id INTEGER,
            FOREIGN KEY (personaje_id) REFERENCES Personajes(id)
        );
    """)

    # ======================================================
    # INSERTAR PERSONAJES
    # ======================================================

    personajes = [
        ("Goku", "Saiyajin"),
        ("Vegeta", "Saiyajin"),
        ("Gohan", "Saiyajin/Humano"),
        ("Piccolo", "Namekuseí"),
        ("Krilin", "Humano"),
        ("Bulma", "Humano"),
        ("Bills / Beerus", "Dios de la Destrucción"),
        ("Whis", "Ángel"),
        ("Trunks", "Saiyajin/Humano"),
        ("Goten", "Saiyajin/Humano"),
        ("Freezer", "Emperador del Mal"),
        ("Cell", "Bioandroide"),
        ("Majin Buu", "Majin"),
        ("Androide 18", "Androide"),
        ("Androide 17", "Androide"),
        ("Mr. Satán", "Humano")
    ]

    cursor.executemany("INSERT INTO Personajes (nombre, universo) VALUES (?,?)", personajes)

    # ======================================================
    # INSERTAR LUGARES
    # ======================================================

    lugares = [
        ("Kame House",),
        ("Capsule Corp",),
        ("La Casa de Goku",),
        ("Templo Sagrado",),
        ("Planeta de Bills",),
        ("Bosque del Oeste",),
        ("Namek",),
        ("Torneo de las Artes Marciales",),
        ("La Habitación del Tiempo",),
        ("Planeta Kaio-sama",)
    ]

    cursor.executemany("INSERT INTO Lugares (nombre) VALUES (?)", lugares)

    # ======================================================
    # INSERTAR PISTAS
    # ======================================================

    pistas = [
        # --- Pistas verdaderas para Vegeta ---
        ("Vegeta estaba discutiendo con Goku por quién comía primero.", 2, 2, 1),
        ("Bulma vio a Vegeta acercarse sospechosamente a la cocina.", 2, 2, 1),
        ("Trunks encontró migas de ramen en la sala de Vegeta.", 2, 2, 1),

        # --- Pistas verdaderas para Beerus ---
        ("Whis dijo que Beerus olía a ramen caliente.", 7, 5, 1),
        ("Goku sintió una presencia de destrucción cerca de su cocina.", 7, 3, 1),
        ("Se escuchó a Beerus diciendo: 'Era mi destino… comer ese ramen'.", 7, 5, 1),

        # --- Pistas falsas ---
        ("Gohan estaba estudiando, no comiendo ramen.", 3, 3, 0),
        ("Freezer estaba planeando conquistar un planeta, no robando ramen.", 11, 7, 0),
        ("Majin Buu estaba durmiendo profundamente.", 13, 6, 0),
        ("Piccolo meditaba en el desierto.", 4, 6, 0),
        ("Mr. Satán estaba dando una conferencia de prensa.", 16, 8, 0)
    ]

    cursor.executemany("""
        INSERT INTO Pistas (descripcion, personaje_id, lugar_id, es_verdadera)
        VALUES (?,?,?,?)
    """, pistas)

    # ======================================================
    # INSERTAR CULPABLES OFICIALES
    # ======================================================

    cursor.executemany("INSERT INTO Culpables (personaje_id) VALUES (?)", [
        (2,),   # Vegeta
        (7,)    # Beerus
    ])

    conn.commit()
    conn.close()


# ========================================================
# FUNCIÓN PARA MOSTRAR MENÚ
# ========================================================

def menu():
    print("\n===============================")
    print(" CASO: ROBO DEL RAMEN DE GOKU")
    print("===============================\n")
    print("Escribe una consulta SQL para investigar.")
    print("Ejemplos útiles:")
    print("  SELECT * FROM Personajes;")
    print("  SELECT * FROM Lugares;")
    print("  SELECT * FROM Pistas;")
    print("  SELECT * FROM Pistas WHERE es_verdadera = 1;")
    print("\nPara salir escribe: salir\n")


# ========================================================
# FUNCIÓN: EL JUEGO
# ========================================================

def jugar():
    crear_base()
    conn = sqlite3.connect("dragonball.db")
    cursor = conn.cursor()

    print("\n============================================")
    print("     BIENVENIDO AL CASO DRAGON BALL")
    print("============================================")
    print("Tu misión: descubrir quién robó el ramen de Goku.")
    print("Usa consultas SQL para investigar.")
    print("============================================\n")

    while True:
        menu()
        query = input("SQL> ")

        if query.lower() == "salir":
            print("Saliendo del juego...")
            break

        try:
            cursor.execute(query)
            filas = cursor.fetchall()

            for fila in filas:
                print(fila)

        except Exception as e:
            print("Error en la consulta:", e)

    conn.close()


# ========================================================
# EJECUCIÓN
# ========================================================

if __name__ == "__main__":
    jugar()