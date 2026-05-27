#Nombre: Brayan Alexander Gil Pardo
#Grupo:  213022_736
#Programa: Fundamentos de Programacion
#Codigo Fuente: Autoria Propia
# Programa Matriz de sesiones
sesiones = [
    ["C001", 250, 12],
    ["C002", 45, 2],
    ["C003", 120, 6],
    ["C004", 200, 10],
    ["C005", 80, 4]
]

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

print("INFORME DE COMPROMISO DE CLIENTES")
print("-" * 40)

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print(f"Cliente: {id_cliente} - Compromiso: {clasificacion}")
    
