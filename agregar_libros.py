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
    Cumple el primer punto: Consulta TODAS las páginas de libros existentes.
    """
    print("--- Punto 1: Consultando TODAS las páginas del catálogo ---")
    
    todos_los_libros = []
    pagina_actual = 0
    
    # --- LA CORRECCIÓN MÁS IMPORTANTE ESTÁ AQUÍ ---
    # Hacemos un bucle para pedir página por página hasta que no haya más.
    while True:
        try:
            url = f"{BASE_URL}/books"
            params = {'page': pagina_actual}
            
            response = requests.get(url, headers=HEADERS, params=params, timeout=10)
            response.raise_for_status()
            
            libros_de_esta_pagina = response.json()
            
            # Si la página viene vacía, significa que llegamos al final.
            if not libros_de_esta_pagina:
                break
            
            # Agregamos los libros de esta página a nuestra lista maestra.
            todos_los_libros.extend(libros_de_esta_pagina)
            
            print(f"Página {pagina_actual} leída con éxito. Libros hasta ahora: {len(todos_los_libros)}")
            
            # Pasamos a la siguiente página.
            pagina_actual += 1
            
        except requests.exceptions.RequestException as e:
            print(f"Error al conectar con la API en la página {pagina_actual}: {e}")
            break
            
    print(f"\nConsulta finalizada. Se encontraron {len(todos_los_libros)} libros en total en el catálogo.")
    return todos_los_libros

def punto_2_agregar_50_libros(libros_existentes):
    """
    Cumple el segundo punto: Agrega 50 libros adicionales, comenzando desde el ID correcto.
    """
    print("\n--- Punto 2: Agregando 50 Libros Nuevos y Aleatorios ---")
    
    ids_existentes = [libro['id'] for libro in libros_existentes if 'id' in libro]
    ultimo_id = max(ids_existentes) if ids_existentes else 0
    print(f"El último ID encontrado es {ultimo_id}. Se comenzará a crear desde el ID {ultimo_id + 1}.")
    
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
                libros_recien_creados.append(payload)
            else:
                print(f"[FALLO] Libro {i}/50. Status: {r.status_code}, Resp: {r.text}")
        except Exception as e:
            print(f"Error de conexión al crear libro {i}/50: {e}")
        
        time.sleep(1)
        
    print(f"\nProceso finalizado. Se crearon exitosamente {len(libros_recien_creados)} libros.")
    return libros_recien_creados

def punto_3_listar_libros_creados(lista_de_creados):
    """
    Cumple el tercer punto: Lista la totalidad de los libros que se acaban de crear.
    """
    print("\n--- Punto 3: Listado de la Totalidad de los Libros Creados ---")
    if not lista_de_creados:
        print("No se creó ningún libro en esta sesión.")
        return
        
    print(f"A continuación, se muestran los {len(lista_de_creados)} libros que se generaron:")
    print(json.dumps(lista_de_creados, indent=2, ensure_ascii=False))

def main():
    libros_actuales = punto_1_consultar_y_ordenar()
    nuevos_libros = punto_2_agregar_50_libros(libros_actuales)
    punto_3_listar_libros_creados(nuevos_libros)
    print("\n¡Tarea completada! Revisa el navegador para ver los resultados.")

if __name__ == "__main__":
    main()
