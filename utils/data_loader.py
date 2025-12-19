#!/usr/bin/env python3
"""
Utilidades para cargar y gestionar la base de datos de preguntas
"""
import json
import random
import copy
from pathlib import Path
from typing import List, Dict, Optional

def cargar_bd_preguntas(ruta: str = "data/preguntas.json") -> Dict:
    """Carga la base de datos de preguntas"""
    with open(ruta, 'r', encoding='utf-8') as f:
        return json.load(f)

def filtrar_preguntas(
    preguntas: List[Dict],
    dificultad: Optional[str] = None,
    modulo: Optional[str] = None,
    unidad: Optional[str] = None,
    origen: Optional[str] = None
) -> List[Dict]:
    """Filtra preguntas según criterios"""
    resultado = preguntas.copy()
    
    if dificultad:
        resultado = [p for p in resultado if p.get('dificultad') == dificultad]
    
    if modulo:
        resultado = [p for p in resultado if p.get('modulo') == modulo]
    
    if unidad:
        resultado = [p for p in resultado if p.get('unidad_didactica') == unidad]
    
    if origen:
        resultado = [p for p in resultado if p.get('origen') == origen]
    
    return resultado

def seleccionar_preguntas(
    preguntas: List[Dict],
    num_preguntas: int,
    dificultad: Optional[str] = None,
    num_opciones: int = 4,
    mezclar_origenes: bool = True
) -> List[Dict]:
    """Selecciona preguntas aleatoriamente con filtros"""
    
    # Filtrar por dificultad si se especifica
    if dificultad and dificultad != "Todas":
        preguntas_filtradas = filtrar_preguntas(preguntas, dificultad=dificultad)
    else:
        preguntas_filtradas = preguntas.copy()
    
    # Si no hay suficientes, intentar rellenar con otras dificultades
    if len(preguntas_filtradas) < num_preguntas:
        faltantes = num_preguntas - len(preguntas_filtradas)
        otras = [p for p in preguntas if p not in preguntas_filtradas]
        if otras:
            preguntas_filtradas.extend(random.sample(otras, min(len(otras), faltantes)))
    
    # Seleccionar aleatoriamente
    num_seleccionar = min(len(preguntas_filtradas), num_preguntas)
    seleccionadas_originales = random.sample(preguntas_filtradas, num_seleccionar)
    
    # IMPORTANTE: Hacer deep copy para no modificar la BD original
    seleccionadas = copy.deepcopy(seleccionadas_originales)
    
    # Ajustar número de opciones y barajar cada pregunta
    for pregunta in seleccionadas:
        ajustar_opciones(pregunta, num_opciones)
        # Barajar opciones DESPUÉS de ajustar para asegurar aleatoriedad
        random.shuffle(pregunta['opciones'])
    
    return seleccionadas

def ajustar_opciones(pregunta: Dict, num_opciones: int):
    """Ajusta el número de opciones de una pregunta"""
    opciones_originales = pregunta['opciones'].copy()
    respuesta_correcta = pregunta['respuesta_correcta']
    
    if len(opciones_originales) <= num_opciones:
        return  # Ya tiene el número adecuado o menos
    
    # Asegurar que la respuesta correcta esté incluida
    opciones_nuevas = [respuesta_correcta]
    
    # Añadir opciones incorrectas aleatorias
    incorrectas = [op for op in opciones_originales if op != respuesta_correcta]
    num_incorrectas_necesarias = num_opciones - 1
    opciones_nuevas.extend(random.sample(incorrectas, min(len(incorrectas), num_incorrectas_necesarias)))
    
    pregunta['opciones'] = opciones_nuevas

def obtener_estadisticas(preguntas: List[Dict]) -> Dict:
    """Calcula estadísticas de las preguntas"""
    stats = {
        'total': len(preguntas),
        'por_dificultad': {},
        'por_origen': {},
        'por_modulo': {}
    }
    
    for p in preguntas:
        # Por dificultad
        dif = p.get('dificultad', 'Unknown')
        stats['por_dificultad'][dif] = stats['por_dificultad'].get(dif, 0) + 1
        
        # Por origen
        orig = p.get('origen', 'Unknown')
        stats['por_origen'][orig] = stats['por_origen'].get(orig, 0) + 1
        
        # Por módulo
        mod = p.get('modulo', 'Unknown')
        stats['por_modulo'][mod] = stats['por_modulo'].get(mod, 0) + 1
    
    return stats
