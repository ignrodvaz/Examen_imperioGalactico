from collections import Counter, defaultdict
import csv
from typing import NamedTuple 
from datetime import date, datetime 
 
Mision = NamedTuple("Mision", [ 
    ("comandante", str), 
    ("sistema", str), 
    ("controlado", bool), 
    ("fecha_inicio", date), 
    ("fecha_fin", date | None), 
    ("tipo_mision", str), 
    ("num_unidades", int), 
    ("coste_mensual", float), 
    ("recursos", list[str]) 
]) 

def lee_misiones(ruta_fichero: str) -> list[Mision]:
    with open(ruta_fichero, encoding="utf-8") as f:
        lector = csv.reader(f, delimiter=";")
        next(lector)
        lista_misiones = []
        for(comandante, sistema, controlado, fecha_inicio, fecha_fin, tipo_mision, num_unidades, coste_mensual, recursos) in lector:
            controlado = parsea_controlado(controlado)
            fecha_inicio = datetime.strptime(fecha_inicio, "%Y-%m-%d").date()
            fecha_fin = parsea_fecha_fin(fecha_fin)
            num_unidades = int(num_unidades)
            coste_mensual = float(coste_mensual)
            recursos = parsea_recursos(recursos)
            misiones = Mision(comandante, sistema, controlado, fecha_inicio, fecha_fin, tipo_mision, num_unidades, coste_mensual, recursos)
            lista_misiones.append(misiones)
    return lista_misiones

def parsea_recursos(recursos):
    return recursos.strip().split("#")
            
def parsea_fecha_fin(fecha_fin):
    if not fecha_fin:
        return None
    return datetime.strptime(fecha_fin, "%Y-%m-%d").date()
            
def parsea_controlado(controlado):
    if controlado.strip().lower() == "no":
        return False
    else:
        return True
    
def comandante_ocioso(misiones: list[Mision]) -> str:
    dicc = defaultdict(list)
    for mision in misiones:
        if mision.fecha_fin is not None:
            dicc[mision.comandante].append(mision)
    max_dias_ocioso = 0
    comandante_mas_vago = None
    
    for nombre, lista_misiones in dicc.items():
        lista_misiones.sort(key=lambda lista_misiones:lista_misiones.fecha_inicio)
        for i in range(1, len(lista_misiones) - 1):
            mision_actual = lista_misiones[i]
            mision_siguiente = lista_misiones[i+1]
            dias_sin_mision = (mision_siguiente.fecha_inicio - mision_actual.fecha_inicio).days
            if dias_sin_mision > max_dias_ocioso:
                comandante_mas_vago = nombre
    return comandante_mas_vago

def comandante_mas_activo_por_mes(misiones: list[Mision]) -> dict[tuple[int, int], str]:
    conteo_mensual = defaultdict(Counter)
    for mision in misiones:
        clave_fecha = (mision.fecha_inicio.year, mision.fecha_inicio.month)
        conteo_mensual[clave_fecha][mision.comandante] += 1
        
    resultado = {}
    for fecha, contadores in sorted(conteo_mensual.items()):
        ganador = max(contadores, key=contadores.get)
        resultado[fecha] = ganador
    return resultado

def coste_de_recursos(misiones: list[Mision], n: int = 3) -> list[tuple[str, float]]:
    suma_costes = defaultdict(float)
    conteo_veces = defaultdict(int)
    
    for mision in misiones:
        for recurso in mision.recursos:
            suma_costes[recurso] += mision.coste_mensual
            conteo_veces[recurso] += 1
    lista_medias = []
    
    for recurso, coste_total in suma_costes.items():
        cantidad = conteo_veces[recurso]
        if cantidad > 0:
            media = coste_total / cantidad
            lista_medias.append((recurso, media))
            
    ranking = sorted(lista_medias, key=lambda x:x[1], reverse=True)
    return ranking[:n]

def estadisticas_sistemas_rebeldes(misiones: list[Mision], tipo_mision: str | None = None) -> list[tuple[str, int, float]]:
    #Clave del diccionario = Nombre del sistema
    #Numero total de dias que el sistema ha tenido misiones dicc[nombreSistema] += dias
    contador_dias = defaultdict(int)
    #Media de unidades desplegadas en esas misiones
    contador_unidades = defaultdict(int)
    contador_misiones = defaultdict(int)
    for mision in misiones:
        if mision.controlado == False:
            if tipo_mision is None or mision.tipo_mision == tipo_mision:
                if mision.fecha_fin is not None:
                    contador_dias[mision.sistema] += (mision.fecha_fin - mision.fecha_inicio).days
                    contador_unidades[mision.sistema] += mision.num_unidades
                    contador_misiones[mision.sistema] += 1
    
    resultado = []
    for sistema in contador_dias:
        dias_totales = contador_dias[sistema]
        unidades = contador_unidades[sistema]
        cont_misiones = contador_misiones[sistema]
        media = unidades / cont_misiones
        resultado.append((sistema, dias_totales, media))
    return resultado

def recursos_por_tipo(misiones: list[Mision]) -> dict[str: dict[str:int]]:
    dicc = defaultdict(lambda: defaultdict(int))
    for mision in misiones:
        #Clave diccionario los distintos tipos de mision
        #Clave segundo diccionario nombres de los recursos
        #Valor segundo diccionario, numero de misiones finalizadas (fecha_fin no es None) que hayan utilizado ese recurso
        if mision.fecha_fin is not None:
            for recurso in mision.recursos:
                dicc[mision.tipo_mision][recurso] += 1
    resultado = {}
    for recurso, diccionario_recursos in dicc.items():
        resultado[recurso] = dict(diccionario_recursos)
    return resultado