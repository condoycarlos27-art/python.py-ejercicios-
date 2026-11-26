# Problema 3: Acceso al laboratorio
es_estudiante = input("¿Es estudiante? (S/N): ").upper()
if es_estudiante == "S":
    tiene_carnet = input("¿Tiene carné vigente? (S/N): ").upper()
    if tiene_carnet == "S":
        print("Acceso permitido")
    else:
        print("Acceso denegado")
else:
    autorizacion = input("¿Tiene autorización especial? (S/N): ").upper()
    if autorizacion == "S":
        print("Ingreso temporal")
    else:
        print("Acceso denegado")