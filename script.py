import psycopg2
from psycopg2 import Error

# Inicialización global para evitar NameError en el bloque finally
connection = None
cursor = None

def ejecutar_laboratorio():
    global connection, cursor
    
    try:
        # 1. Parámetros de conexión
        connection = psycopg2.connect(
            user="usuario_admin",
            password="mi_contraseña",
            host="127.0.0.1",
            port="5432",
            database="laboratorio_db"
        )
        
        cursor = connection.cursor()
        print("--- Estado: Conexión establecida exitosamente ---")

        # 2. Creación de la estructura (Tabla)
        # Usamos IF NOT EXISTS para evitar errores en ejecuciones posteriores
        ddl_query = '''CREATE TABLE IF NOT EXISTS usuarios (
                            id SERIAL PRIMARY KEY,
                            nombre VARCHAR(100) NOT NULL,
                            fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                        );'''
        cursor.execute(ddl_query)
        connection.commit()
        print("1. Estructura de tabla verificada/creada.")

        # 3. Manipulación de datos (Insert)
        dml_query = "INSERT INTO usuarios (nombre) VALUES (%s);"
        cursor.execute(dml_query, ('Estudiante de Ingeniería',))
        connection.commit()
        print("2. Fila insertada correctamente.")

        # 4. Recuperación de datos (Select)
        cursor.execute("SELECT id, nombre, fecha_creacion FROM usuarios ORDER BY id DESC LIMIT 1;")
        fila = cursor.fetchone()
        
        print("\n--- Verificación de Datos en PostgreSQL ---")
        if fila:
            print(f"ID: {fila[0]} | Usuario: {fila[1]} | Registro: {fila[2]}")
        
    except (Exception, Error) as error:
        print(f"\n[ERROR] Fallo en la operación: {error}")
    
    finally:
        # Cierre seguro de recursos
        if cursor:
            cursor.close()
        if connection:
            connection.close()
            print("\n--- Estado: Conexión cerrada ---")

if __name__ == "__main__":
    ejecutar_laboratorio()