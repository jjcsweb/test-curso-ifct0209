#!/usr/bin/env python3
"""
Script para validar la base de datos de preguntas
"""
import json
import sys
from pathlib import Path

def validar_pregunta(pregunta, index):
    """Valida una pregunta individual"""
    errores = []
    advertencias = []
    
    # Campos obligatorios
    campos_obligatorios = [
        'id_pregunta', 'origen', 'modulo', 'modulo_nombre',
        'unidad_didactica', 'unidad_nombre', 'tema', 'enunciado',
        'tipo_pregunta', 'opciones', 'respuesta_correcta',
        'explicacion_valiosa', 'explicacion_error_comun', 'dificultad'
    ]
    
    for campo in campos_obligatorios:
        if campo not in pregunta:
            errores.append(f"Pregunta {index}: Falta campo obligatorio '{campo}'")
    
    # Validaciones específicas
    if 'opciones' in pregunta:
        if len(pregunta['opciones']) < 2 or len(pregunta['opciones']) > 4:
            errores.append(f"Pregunta {index}: Debe tener entre 2 y 4 opciones")
        
        if 'respuesta_correcta' in pregunta:
            if pregunta['respuesta_correcta'] not in pregunta['opciones']:
                errores.append(f"Pregunta {index}: La respuesta correcta no está en las opciones")
    
    # Longitud de explicaciones
    if 'explicacion_valiosa' in pregunta:
        if len(pregunta['explicacion_valiosa']) < 50:
            advertencias.append(f"Pregunta {index} ({pregunta.get('id_pregunta', '?')}): Explicación valiosa muy corta ({len(pregunta['explicacion_valiosa'])} caracteres)")
    
    if 'explicacion_error_comun' in pregunta:
        if len(pregunta['explicacion_error_comun']) < 30:
            advertencias.append(f"Pregunta {index} ({pregunta.get('id_pregunta', '?')}): Explicación de error muy corta")
    
    # Validar dificultad
    if 'dificultad' in pregunta:
        if pregunta['dificultad'] not in ['Baja', 'Media', 'Alta']:
            errores.append(f"Pregunta {index}: Dificultad inválida (debe ser Baja, Media o Alta)")
    
    # Validar origen
    if 'origen' in pregunta:
        if pregunta['origen'] not in ['curso', 'ia']:
            errores.append(f"Pregunta {index}: Origen inválido (debe ser 'curso' o 'ia')")
    
    return errores, advertencias

def validar_bd(ruta_json):
    """Valida toda la base de datos"""
    try:
        with open(ruta_json, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"❌ Error: No se encontró el archivo {ruta_json}")
        return False
    except json.JSONDecodeError as e:
        print(f"❌ Error: JSON inválido - {e}")
        return False
    
    print(f"📦 Validando base de datos: {ruta_json}")
    print(f"   Versión: {data.get('version', 'N/A')}")
    print(f"   Fecha: {data.get('fecha_actualizacion', 'N/A')}")
    print()
    
    preguntas = data.get('preguntas', [])
    total_errores = []
    total_advertencias = []
    ids_vistos = set()
    
    # Validar cada pregunta
    for i, pregunta in enumerate(preguntas, 1):
        errores, advertencias = validar_pregunta(pregunta, i)
        total_errores.extend(errores)
        total_advertencias.extend(advertencias)
        
        # Verificar IDs únicos
        id_pregunta = pregunta.get('id_pregunta')
        if id_pregunta:
            if id_pregunta in ids_vistos:
                total_errores.append(f"ID duplicado: {id_pregunta}")
            ids_vistos.add(id_pregunta)
    
    # Estadísticas
    print(f"📊 ESTADÍSTICAS")
    print(f"   Total de preguntas: {len(preguntas)}")
    
    if 'estadisticas' in data:
        stats = data['estadisticas']
        if 'por_origen' in stats:
            print(f"   Por origen:")
            for origen, cantidad in stats['por_origen'].items():
                print(f"     - {origen}: {cantidad}")
        
        if 'por_dificultad' in stats:
            print(f"   Por dificultad:")
            for dif, cantidad in stats['por_dificultad'].items():
                print(f"     - {dif}: {cantidad}")
    
    print()
    
    # Mostrar errores
    if total_errores:
        print(f"❌ ERRORES ({len(total_errores)}):")
        for error in total_errores[:10]:  # Mostrar primeros 10
            print(f"   • {error}")
        if len(total_errores) > 10:
            print(f"   ... y {len(total_errores) - 10} errores más")
        print()
    
    # Mostrar advertencias
    if total_advertencias:
        print(f"⚠️  ADVERTENCIAS ({len(total_advertencias)}):")
        for adv in total_advertencias[:5]:  # Mostrar primeras 5
            print(f"   • {adv}")
        if len(total_advertencias) > 5:
            print(f"   ... y {len(total_advertencias) - 5} advertencias más")
        print()
    
    # Resultado final
    if not total_errores:
        print("✅ Validación EXITOSA - No se encontraron errores")
        if total_advertencias:
            print(f"   ({len(total_advertencias)} advertencias no críticas)")
        return True
    else:
        print(f"❌ Validación FALLIDA - {len(total_errores)} errores encontrados")
        return False

if __name__ == "__main__":
    ruta = sys.argv[1] if len(sys.argv) > 1 else "data/preguntas.json"
    exito = validar_bd(ruta)
    sys.exit(0 if exito else 1)
