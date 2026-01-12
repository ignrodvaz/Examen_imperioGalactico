from misiones import *

datos = lee_misiones("./data/misiones.csv")

print(f"Total misiones leidas: {len(datos)}")

print("Primeras 3 misiones")
for dato in datos[:3]:
    print(dato)
    
print("Ultimas 3 misiones")
for dato in datos[-3:]:
    print(dato)
    
print("---------------------------------------------------------")
print(comandante_ocioso(datos))

print("---------------------------------------------------------")
print(comandante_mas_activo_por_mes(datos))

print("---------------------------------------------------------")
print(coste_de_recursos(datos, 4))

print("---------------------------------------------------------")
print(estadisticas_sistemas_rebeldes(datos))

print("---------------------------------------------------------")
print(recursos_por_tipo(datos))