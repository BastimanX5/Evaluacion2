import requests
from faker import Faker
import time
import json

# --- Configuración General ---
# Usa el último token válido que obtuviste
API_KEY = "cisco|b8sR-PpfIkR8GjfrDdpFHOGrGNzmQaLqTnbb6TcHCZ4" 
BASE_URL = "http://library.demo.local/api/v1"
HEADERS = {
    "X-API-KEY": API_KEY,
    "Content-Type": "application/json"
}

# Inicializa Faker para generar datos aleatorios
fake = Faker('es_ES')

def punto_1_consultar_y_ordenar():
    """
    Cumple el primer punto: Realiza una consulta a la API para ordenar
    todos los libros del catálogo por autor y asegura que la respuesta
    incluya el ISBN de cada libro.
    """
    print("--- Punto 1: Consultando y Ordenando Libros Existentes ---")
    url = f"{BASE_URL}/books"
    params = {
        'sortBy': 'author',
        'includeISBN': 'true'
    }
    
    try:
        response = requests.get(url, headers=HEADERS, params=params, timeout=10)
        response.raise_for_status()
        libros = response.json()
        print(f"Consulta exitosa. Se encontraron {len(libros)} libros en el catálogo.")
        print("Mostrando los libros ordenados por autor (con ISBN):")
        print(json.dumps(libros, indent=2, ensure_ascii=False))
        return libros
    except requests.exceptions.RequestException as e:
        print(f"Error al conectar con la API: {e}")
        return []

def punto_2_agregar_50_libros(libros_existentes):
    """
    Cumple el segundo punto: Agrega 50 libros adicionales a la biblioteca,
    generados al azar.
    """
    print("\n--- Punto 2: Agregando 50 Libros Nuevos y Aleatorios ---")
    
    ids_existentes = [libro['id'] for libro in libros_existentes if 'id' in libro]
    ultimo_id = max(ids_existentes) if ids_existentes else 0
    
    libros_recien_creados = []
    
    for i in range(1, 51):
        nuevo_id = ultimo_id + i
        payload = {
            "id": nuevo_id,
            "title": fake.sentence(nb_words=5).rstrip('.').title(),
            "author": fake.name(),
            "isbn": fake.isbn13(),
            "publisher": fake.company(),
            "year": int(fake.year())
        }
        
        try:
            url = f"{BASE_URL}/books"
            r = requests.post(url, json=payload, headers=HEADERS, timeout=10)
            if r.status_code in [200, 201]:
                print(f"[OK] Libro {i}/50 creado con ID {nuevo_id}.")
                # SOLUCIÓN: Guardamos el payload que ENVIAMOS, no la respuesta buggy de la API.
                libros_recien_creados.append(payload)
            else:
                print(f"[FALLO] Libro {i}/50. Status: {r.status_code}, Resp: {r.text}")
        except Exception as e:
            print(f"Error de conexión al crear libro {i}/50: {e}")
        time.sleep(0.1)
        
    print(f"\nProceso finalizado. Se crearon exitosamente {len(libros_recien_creados)} libros.")
    return libros_recien_creados

def punto_3_listar_libros_creados(lista_de_creados):
    """
    Cumple el tercer punto: Lista la totalidad de los libros creados.
    """
    print("\n--- Punto 3: Listado de la Totalidad de los Libros Creados ---")
    if not lista_de_creados:
        print("No se creó ningún libro en esta sesión.")
        return
        
    print(f"A continuación, se muestran los {len(lista_de_creados)} libros que se generaron y agregaron:")
    # Usamos json.dumps para una visualización bonita y ordenada
    print(json.dumps(lista_de_creados, indent=2, ensure_ascii=False))

def main():
    """
    Función principal que orquesta la ejecución de todos los puntos del requerimiento.
    """
    # Punto 1: Consultar y mostrar libros ordenados
    libros_actuales = punto_1_consultar_y_ordenar()
    
    # Punto 2: Crear 50 libros nuevos
    nuevos_libros = punto_2_agregar_50_libros(libros_actuales)
    
    # Punto 3: Listar los libros que se acaban de crear
    punto_3_listar_libros_creados(nuevos_libros)
    
    print("\n¡Tarea completada!")

if __name__ == "__main__":
    main()
