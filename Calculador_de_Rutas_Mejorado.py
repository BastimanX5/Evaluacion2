import requests
import json

API_KEY = "9964ea9c-6143-4949-94e7-b45b280226a6"
BASE_URL = "https://graphhopper.com/api/1/route"

def obtener_ruta(origen, destino, api_key):
    """
    Se conecta a la API de GraphHopper y solicita una ruta.
    """

    params = {
        'key': api_key,
        'point': [origen, destino],
        'vehicle': 'car',
        'elevation': 'false',
        'instructions': 'true',
        'locale': 'es'  
    }
    
    try:
        response = requests.get(BASE_URL, params=params, timeout=15)
        response.raise_for_status()  
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"\nError de conexión: No se pudo comunicar con el servidor. Detalles: {e}")
        return None

def mostrar_ruta(datos_ruta):
    """
    Procesa y muestra la información de la ruta de forma amigable.
    """
    
    if "paths" not in datos_ruta or not datos_ruta["paths"]:
        print("\nNo se pudo encontrar una ruta entre los puntos especificados. Intenta con lugares más específicos.")
        return

   
    ruta = datos_ruta['paths'][0]

    
    distancia_km = ruta['distance'] / 1000  
    duracion_min = ruta['time'] / 1000 / 60  

    print("\n--- Resumen del Viaje ---")
    print(f"Distancia total: {distancia_km:.2f} km")
    print(f"Tiempo estimado: {duracion_min:.2f} minutos")
    
  
    print("\n--- Instrucciones Paso a Paso ---")
    instrucciones = ruta.get('instructions', [])
    if not instrucciones:
        print("No hay instrucciones detalladas disponibles para esta ruta.")
    else:
        for i, instruccion in enumerate(instrucciones):
            
            distancia_paso_km = instruccion['distance'] / 1000
            print(f"{i+1}. {instruccion['text']} (durante {distancia_paso_km:.2f} km)")
    
    print("\n" + "="*40)


def main():
    """
    Función principal que maneja la interacción con el usuario.
    """
   
    print("="*40)
    print("Bienvenido al Planificador de Rutas de la Biblioteca Nacional")
    print("="*40)


    while True:

        print("\nIntroduce las coordenadas de los puntos (o escribe 's' o 'salir' para terminar).")
        origen_str = input("Punto de partida (lat,lon): ")
        if origen_str.lower() in ["s", "salir"]:
            break
        
        destino_str = input("Punto de destino (lat,lon): ")
        if destino_str.lower() in ["s", "salir"]:
            break
            
        datos = obtener_ruta(origen_str, destino_str, API_KEY)
        
        if datos:
            mostrar_ruta(datos)

    print("\n¡Gracias por usar el planificador de rutas! ¡Hasta luego!")


if __name__ == "__main__":
    main()