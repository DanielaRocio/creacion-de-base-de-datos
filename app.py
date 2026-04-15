import sqlite3

conn = sqlite3.connect("instituto.db")

#CREACION DE LA TABLA CURSOS
conn.execute(
    """
    CREATE TABLE IF NOT EXISTS cursos(
        id INTEGER PRIMARY KEY,
        descripcion TEXT NOT NULL,
        horas INTEGER NOT NULL
    )
    """
    
) 
# CREACION DE LA TABLA ESTUDIANTES
conn.execute(
    """
    CREATE TABLE IF NOT EXISTS estudiantes(
        id INTEGER PRIMARY KEY,
        nombre TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        fecha_nacimiento DATE NOT NULL
    )
    """
    
)

# CREACION DE LA TABLA INSCRIPCIONES
conn.execute(
    """
    CREATE TABLE IF NOT EXISTS inscripciones(
        id INTEGER PRIMARY KEY,
        fecha TEXT NOT NULL,
        curso_id INTEGER NOT NULL,
        estudiante_id INTEGER NOT NULL,
        FOREIGN KEY (curso_id) REFERENCES cursos(id),
        FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id)
    )
    """
)



#insertando datos en la tabla inscripciones
conn.execute("""
INSERT INTO inscripciones(fecha, curso_id, estudiante_id) VALUES
('2026-01-10', 1, 1),
('2026-01-11', 2, 2),
('2026-01-12', 3, 3),
('2026-01-13', 4, 4),
('2026-01-14', 5, 5),
('2026-01-15', 6, 6),
('2026-01-16', 7, 7),
('2026-01-17', 8, 8),
('2026-01-18', 9, 9),
('2026-01-19', 10, 10)
""")


conn.commit()
# PARA VISUALIZAR LOS DATOS DE LA TABLA CURSOS
print("\nCURSOS")
cursor = conn.execute("SELECT * FROM cursos")
for row in cursor:
    print(row)
# PARA VISUALIZAR LOS DATOS DE LA TABLA estudiantes
print("\nESTUDIANTES")
cursor = conn.execute("SELECT * FROM estudiantes")
for row in cursor:
    print(row)
# PARA VISUALIZAR LOS DATOS DE LA TABLA inscripciones
print("\nINSCRIPCIONES")
cursor = conn.execute("SELECT * FROM cursos")
for row in cursor:
    print(row)

