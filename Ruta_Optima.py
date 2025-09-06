from geopy.geocoders import Nominatim
from geopy.distance import great_circle
import pandas as pd
import time

# Punto de inicio
punto_inicio = "El Golf, Concepción, Biobío, Chile"

# Lista de direcciones corregidas (todas en Biobío, Chile)
direcciones = [
    punto_inicio,
    "Carlos Droguett 7786, San Pedro de la Paz",
    "Pasaje Luis Alberto Heiremans, Villa Francisco Coloane, San Pedro de la Paz",  # reemplazo de "Calle Luis Alberto"
    "Cayuman Epu 887, San Pedro de la Paz",
    "Raúl Silva Castro 7779, Villa Francisco Coloane, San Pedro de la Paz",
    "Genaro Prieto Sur 16, San Pedro de la Paz",
    "Felipe Camiroaga 275, Villa El Rosario, San Pedro de la Paz",
    "Benjamín Subercaseaux 275, Villa El Rosario, San Pedro de la Paz",
    "Edgardo Garrido 7924, Villa El Rosario, San Pedro de la Paz",
    "Villa Los Fundadores, San Pedro de la Paz",  # reemplazo de "Roque Esteban 505"
    "Daniel de la Vega 7738, San Pedro, San Pedro de la Paz",
    "Mario Bahamonde 7806, Francisco Coloane, San Pedro de la Paz",
    "Felipe Camiroaga 138, Villa El Rosario, San Pedro de la Paz",
    "María Luisa Bombal 325, San Pedro de la Paz",
    "Calle Michimalonco 922, San Pedro de la Paz",  # reemplazo de "Pasaje Paine Kayu"
    "Benjamín Subercaseaux 55, San Pedro de la Paz",
    "Calle 6 Poniente, San Pedro de la Paz",  # reemplazo de "Calle 6 Poniente 419"
    "Benjamín Subercaseaux 365, Villa El Rosario, San Pedro de la Paz",
    "Manuel Blanco Encalada 7900, Villa El Rosario, San Pedro de la Paz",
    "Estación Lomas Coloradas, San Pedro de la Paz",  # reemplazo de "Felipe Camiroaga, Lomas Coloradas"
    "Calle Daniel de la Vega, San Pedro de la Paz",  # reemplazo de "Daniel de la Vega, Lomas Coloradas"
    "Benjamín Subercaseaux 337, San Pedro de la Paz",
    "Javiera Carrera 7353, San Pedro de la Paz",
    "Francisco Antonio Encina 7829, San Pedro de la Paz",
    "Calle Progreso, Villa El Rosario, San Pedro de la Paz",  # reemplazo de "Calle Progreso, Villa El Rosario"
    "Cayuman Epu 855, San Pedro de la Paz",
    "Javiera Carrera 6905, San Pedro de la Paz",
    "Felipe Camiroaga 458, San Pedro de la Paz",
    "Calle Progreso, Villa El Rosario, San Pedro de la Paz",  # reemplazo de "Calle Progreso 7900"
    "Lomas Coloradas 6637, San Pedro de la Paz",
    "Felipe Camiroaga s/n, San Pedro de la Paz",
    "Francisco Antonio Encina 7620, San Pedro de la Paz",
    "Francisco Antonio Encina 7520, San Pedro de la Paz",
    "Edgardo Garrido 7982, Villa El Rosario, San Pedro de la Paz",
    "Los Carrera 599, Chiguayante",
    "José Abelardo Núñez 218, Chiguayante",
    "Pedro Aguirre Cerda 611, Santa Juana",
    "Ricardo Ríos 683, Santa Juana"
]

# Inicializar geolocalizador
geolocator = Nominatim(user_agent="ruta_optima_martes")
coordenadas = []
fallidas = []

# Geocodificación con manejo de errores
for direccion in direcciones:
    try:
        location = geolocator.geocode(direccion)
        if location:
            coordenadas.append((direccion, (location.latitude, location.longitude)))
            print(f"Encontrada: {direccion} -> ({location.latitude}, {location.longitude})")
        else:
            print(f"No se encontró: {direccion}")
            fallidas.append(direccion)
    except Exception as e:
        print(f"Error con {direccion}: {e}")
        fallidas.append(direccion)
    time.sleep(1)  # para evitar bloqueo

# Mostrar direcciones no encontradas
if fallidas:
    print("\nDirecciones no encontradas:")
    for f in fallidas:
        print(" -", f)

# Filtrar solo válidas
coordenadas = [c for c in coordenadas if None not in c[1]]

# Algoritmo greedy para ruta óptima
ruta = []
visitados = set()
actual = 0  # punto de inicio
ruta.append(coordenadas[actual])
visitados.add(actual)

while len(visitados) < len(coordenadas):
    min_dist = float('inf')
    siguiente = None
    for i, (_, coord) in enumerate(coordenadas):
        if i not in visitados:
            dist = great_circle(coordenadas[actual][1], coord).km
            if dist < min_dist:
                min_dist = dist
                siguiente = i
    if siguiente is not None:
        ruta.append(coordenadas[siguiente])
        visitados.add(siguiente)
        actual = siguiente

# Guardar resultado en Excel
df_ruta = pd.DataFrame({
    "Orden": range(1, len(ruta) + 1),
    "Dirección": [r[0] for r in ruta],
    "Latitud": [r[1][0] for r in ruta],
    "Longitud": [r[1][1] for r in ruta]
})

df_ruta.to_excel("ruta_optima_martes.xlsx", index=False)
print("Ruta óptima guardada en 'ruta_optima_martes.xlsx'")
