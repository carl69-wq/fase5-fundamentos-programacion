
# Fase 5 - Evaluacion Final POA
# Curso: Fundamentos de Programacion
# Problema 1: Nivel de compromiso de clientes

sesiones = [
    [1001, 240, 12],
    [1002, 45, 5],
    [1003, 120, 2],
    [1004, 150, 6],
    [1005, 200, 7]
]

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


print("=" * 48)
print(" INFORME DE COMPROMISO DE CLIENTES")
print("=" * 48)
print("{:<15} {:<20}".format("ID CLIENTE", "CLASIFICACION"))
print("-" * 48)

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("{:<15} {:<20}".format(id_cliente, clasificacion))

print("-" * 48)
print("Total de sesiones evaluadas:", len(sesiones))
print("=" * 48)
