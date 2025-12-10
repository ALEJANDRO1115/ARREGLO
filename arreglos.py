
# festival_playlist.py

nombres = []
artistas = []
duraciones = []
popularidades = []

def agregar_canciones():
    try:
        cantidad = int(input("¿Cuántas canciones deseas agregar? "))
        for i in range(cantidad):
            print(f"\nCanción {i+1}:")
            nombre = input("Nombre: ")
            artista = input("Artista: ")
            try:
                duracion = float(input("Duración en minutos: "))
                popularidad = int(input("Popularidad (1-100): "))
                if popularidad < 1 or popularidad > 100:
                    raise ValueError("La popularidad debe estar entre 1 y 100.")
            except ValueError as e:
                print("Error en los datos numéricos:", e)
                continue

            nombres.append(nombre)
            artistas.append(artista)
            duraciones.append(duracion)
            popularidades.append(popularidad)
        print("\nCanciones agregadas correctamente.")
    except ValueError:
        print("Debes ingresar un número válido.")

def ver_reportes():
    if not nombres:
        print("No hay canciones registradas.")
        return

    total_canciones = len(nombres)
    duracion_total = sum(duraciones)
    max_pop = max(popularidades)
    min_pop = min(popularidades)
    promedio_pop = sum(popularidades) / total_canciones

    cancion_mas_popular = nombres[popularidades.index(max_pop)]
    cancion_menos_popular = nombres[popularidades.index(min_pop)]

    print("\n--- REPORTES ---")
    print("Número total de canciones:", total_canciones)
    print("Duración total de la playlist:", duracion_total, "minutos")
    print("Canción más popular:", cancion_mas_popular, f"({max_pop})")
    print("Canción menos popular:", cancion_menos_popular, f"({min_pop})")
    print("Promedio de popularidad:", promedio_pop)

def buscar_canciones():
    if not nombres:
        print("No hay canciones registradas.")
        return

    print("\n--- BÚSQUEDA ---")
    print("1. Buscar por artista")
    print("2. Buscar por rango de popularidad")
    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        artista = input("Nombre del artista: ")
        encontrados = [nombres[i] for i in range(len(nombres)) if artistas[i].lower() == artista.lower()]
        if encontrados:
            print("Canciones encontradas:", encontrados)
        else:
            print("No se encontraron canciones de ese artista.")

    elif opcion == "2":
        try:
            min_pop = int(input("Popularidad mínima: "))
            max_pop = int(input("Popularidad máxima: "))
            encontrados = [nombres[i] for i in range(len(nombres)) if min_pop <= popularidades[i] <= max_pop]
            if encontrados:
                print("Canciones encontradas:", encontrados)
            else:
                print("No se encontraron canciones en ese rango.")
        except ValueError:
            print("Debes ingresar valores numéricos válidos.")
    else:
        print("Opción inválida.")

def playlist_recomendada():
    if not nombres:
        print("No hay canciones registradas.")
        return

    promedio_pop = sum(popularidades) / len(popularidades)
    recomendadas = [nombres[i] for i in range(len(nombres)) if popularidades[i] > promedio_pop]

    print("\n--- PLAYLIST RECOMENDADA ---")
    if recomendadas:
        for cancion in recomendadas:
            print(cancion)
    else:
        print("No hay canciones con popularidad superior al promedio.")

def menu():
    while True:
        print("\n===== FESTIVAL PLAYLIST =====")
        print("1. Agregar canciones")
        print("2. Ver reportes")
        print("3. Buscar canciones")
        print("4. Playlist recomendada")
        print("5. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            agregar_canciones()
        elif opcion == "2":
            ver_reportes()
        elif opcion == "3":
            buscar_canciones()
        elif opcion == "4":
            playlist_recomendada()
        elif opcion == "5":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")

if __name__ == "__main__":
    menu()
