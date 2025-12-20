import json
from datetime import datetime

def merge_questions(main_path, lote_path):
    with open(main_path, 'r', encoding='utf-8') as f:
        main_db = json.load(f)
    
    with open(lote_path, 'r', encoding='utf-8') as f:
        new_questions = json.load(f)
        
    # El lote puede ser una lista o un diccionario con 'preguntas'
    if isinstance(new_questions, dict):
        new_questions = new_questions.get('preguntas', [])
        
    # Evitar duplicados por ID
    existing_ids = {p['id_pregunta'] for p in main_db['preguntas']}
    added_count = 0
    
    for q in new_questions:
        if q['id_pregunta'] not in existing_ids:
            main_db['preguntas'].append(q)
            existing_ids.add(q['id_pregunta'])
            added_count += 1
        else:
            print(f"⚠️ Saltando duplicado: {q['id_pregunta']}")
            
    # Actualizar metadatos
    main_db['total_preguntas'] = len(main_db['preguntas'])
    main_db['fecha_actualizacion'] = datetime.now().strftime("%Y-%m-%d")
    
    # Recalcular estadísticas
    stats = {
        "por_origen": {},
        "por_dificultad": {},
        "por_modulo": {}
    }
    for p in main_db['preguntas']:
        o = p.get('origen', 'unknown')
        stats['por_origen'][o] = stats['por_origen'].get(o, 0) + 1
        
        d = p.get('dificultad', 'unknown')
        stats['por_dificultad'][d] = stats['por_dificultad'].get(d, 0) + 1
        
        m = p.get('modulo', 'unknown')
        stats['por_modulo'][m] = stats['por_modulo'].get(m, 0) + 1
        
    main_db['estadisticas'] = stats
    
    with open(main_path, 'w', encoding='utf-8') as f:
        json.dump(main_db, f, indent=4, ensure_ascii=False)
        
    print(f"✅ Se han añadido {added_count} preguntas nuevas.")
    print(f"📊 Nuevo total: {main_db['total_preguntas']} preguntas.")

import sys

if __name__ == "__main__":
    main_file = sys.argv[1] if len(sys.argv) > 1 else 'data/preguntas.json'
    lote_file = sys.argv[2] if len(sys.argv) > 2 else 'data/lote1_preguntas.json'
    merge_questions(main_file, lote_file)

