procesos = [
    {"nombre": "RutinaAgreg", "tiempo_llegada": 0, "duracion": 5, "prioridad": 2},
    {"nombre": "AlertaChoque", "tiempo_llegada": 1, "duracion": 3, "prioridad": 1},
    {"nombre": "SensorTraff", "tiempo_llegada": 2, "duracion": 8, "prioridad": 3}
]

def fcfs(procesos):
    tiempo_actual = 0
    print("=== Planificación FCFS ===")
    for p in procesos:
        if tiempo_actual < p["tiempo_llegada"]:
            tiempo_actual = p["tiempo_llegada"]
        print(f"Ejecutando {p['nombre']} desde {tiempo_actual} hasta {tiempo_actual + p['duracion']}")
        tiempo_actual += p["duracion"]

def prioridad(procesos):
    tiempo_actual = 0
    lista = sorted(procesos, key=lambda x: x["prioridad"])
    print("\n=== Planificación por Prioridad ===")
    for p in lista:
        if tiempo_actual < p["tiempo_llegada"]:
            tiempo_actual = p["tiempo_llegada"]
        print(f"Ejecutando {p['nombre']} (prio {p['prioridad']}) desde {tiempo_actual} hasta {tiempo_actual + p['duracion']}")
        tiempo_actual += p["duracion"]

def simular(procesos, algoritmo="FCFS"):
    tiempo = 0
    procesos_pendientes = [p.copy() for p in procesos]
    terminados = []
    timeline = []


    for p in procesos_pendientes:
        p["restante"] = p["duracion"]


    if algoritmo == "FCFS":
        cola = sorted(procesos_pendientes, key=lambda x: x["tiempo_llegada"])
    elif algoritmo == "PRIORIDAD":
        cola = sorted(procesos_pendientes, key=lambda x: (x["prioridad"], x["tiempo_llegada"]))
    else:
        raise ValueError("Algoritmo no soportado")

    print(f"\n=== Simulación con {algoritmo} ===")


    while len(terminados) < len(procesos):
        fila_tiempo = {"t": tiempo}
        en_ejecucion = None


        disponibles = [p for p in cola if p["tiempo_llegada"] <= tiempo and p["restante"] > 0]

        if disponibles:
            if algoritmo == "FCFS":
                en_ejecucion = min(disponibles, key=lambda x: x["tiempo_llegada"])
            elif algoritmo == "PRIORIDAD":
                en_ejecucion = min(disponibles, key=lambda x: x["prioridad"])


            en_ejecucion["restante"] -= 1
            if en_ejecucion["restante"] == 0:
                terminados.append(en_ejecucion)


        for p in procesos_pendientes:
            if p in terminados:
                fila_tiempo[p["nombre"]] = "Terminado"
            elif en_ejecucion and p["nombre"] == en_ejecucion["nombre"]:
                fila_tiempo[p["nombre"]] = "En ejecución"
            elif p["tiempo_llegada"] > tiempo:
                fila_tiempo[p["nombre"]] = "Nuevo"
            else:
                fila_tiempo[p["nombre"]] = "Listo"

        timeline.append(fila_tiempo)
        tiempo += 1


    col_width = 15
    header = "Tiempo".ljust(7) + "".join(p["nombre"].ljust(col_width) for p in procesos_pendientes)
    print(header)
    print("-" * (7 + col_width * len(procesos_pendientes)))
    for fila in timeline:
        row = str(fila["t"]).ljust(7) + "".join(fila[p["nombre"]].ljust(col_width) for p in procesos_pendientes)
        print(row)

fcfs(procesos)
prioridad(procesos)
simular(procesos, algoritmo="FCFS")
simular(procesos, algoritmo="PRIORIDAD")