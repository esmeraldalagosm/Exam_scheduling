import collections

ARCHIVO_ENTRADA = "estudiantes-en-comun.dat"
ARCHIVO_SALIDA = "trios.dat"

print(f"Leyendo {ARCHIVO_ENTRADA} para construir el grafo...")
graph = collections.defaultdict(set)

try:
    with open(ARCHIVO_ENTRADA, 'r') as f:
        for line in f:
            # Ignorar líneas vacías o comentadas (si las hubiera)
            if not line.strip() or line.startswith('#'):
                continue
            
            parts = line.split()
            if len(parts) < 2:
                continue # Ignorar líneas mal formadas
            
            p, q = parts[0], parts[1]
            
            # Agregamos la arista en ambas direcciones
            graph[p].add(q)
            graph[q].add(p)
            
except FileNotFoundError:
    print(f"Error: No se encontró el archivo '{ARCHIVO_ENTRADA}'.")
    exit()

print(f"Grafo construido. Encontrados {len(graph)} parciales con incompatibilidades.")

#aca a cree grafo de incompatibilidad G. Ahora quiero encontrar los trios incompatibles y ponerlos en trios.dat
#los trios incompatibles son todos los triangulos en G

print("Buscando tríos incompatibles (triángulos)...")
trios_encontrados = set() # Usamos un set para evitar duplicados (p,q,r) = (q,p,r)

nodos = list(graph.keys())

for p in nodos:
    for q in graph[p]: #vecinos de p

        if p >= q: #para evitar duplicados solo "registramos" cuando p >= q.
            continue
        #  r' que sea vecino de 'p' Y de 'q' --> "intersección" de los vecinos de p y q
        for r in graph[p].intersection(graph[q]):
            # para evitar duplicados, solo consideramos r > q
            if q >= r:
                continue
            trio = tuple(sorted((p, q, r))) #los ordeno para evitar duplicados. 
            trios_encontrados.add(trio)

print(f"Se encontraron {len(trios_encontrados)} tríos.")
print(trios_encontrados)

# archivo de salida
try:
    with open(ARCHIVO_SALIDA, 'w') as f:
        for trio in trios_encontrados:
            f.write(f"{trio[0]} {trio[1]} {trio[2]}\n")
            
    print(f"Archivo '{ARCHIVO_SALIDA}' generado.")
    
except IOError:
    print(f"Error: No se pudo escribir en el archivo '{ARCHIVO_SALIDA}'.")
