
import json
import os
from datetime import datetime

def merge_questions(main_file, lot_file):
    with open(main_file, 'r', encoding='utf-8') as f:
        main_data = json.load(f)
    
    with open(lot_file, 'r', encoding='utf-8') as f:
        lot_questions = json.load(f)
    
    main_questions = main_data.get('preguntas', [])
    existing_ids = {q['id_pregunta'] for q in main_questions}
    
    new_questions = []
    for q in lot_questions:
        if q['id_pregunta'] not in existing_ids:
            new_questions.append(q)
            existing_ids.add(q['id_pregunta'])
    
    main_questions.extend(new_questions)
    
    # Update metadata
    main_data['preguntas'] = main_questions
    main_data['total_preguntas'] = len(main_questions)
    main_data['fecha_actualizacion'] = datetime.now().strftime("%Y-%m-%d")
    
    # Update stats
    stats = {
        "por_origen": {},
        "por_dificultad": {},
        "por_modulo": {}
    }
    for q in main_questions:
        origen = q.get('origen', 'unknown')
        stats['por_origen'][origen] = stats['por_origen'].get(origen, 0) + 1
        
        diff = q.get('dificultad', 'unknown')
        stats['por_dificultad'][diff] = stats['por_dificultad'].get(diff, 0) + 1
        
        mod = q.get('modulo', 'unknown')
        stats['por_modulo'][mod] = stats['por_modulo'].get(mod, 0) + 1
        
    main_data['estadisticas'] = stats
    
    with open(main_file, 'w', encoding='utf-8') as f:
        json.dump(main_data, f, ensure_ascii=False, indent=4)
    
    print(f"Successfully added {len(new_questions)} new questions to {main_file}")
    print(f"Total questions: {main_data['total_preguntas']}")

if __name__ == "__main__":
    merge_questions('data/preguntas.json', 'data/lote4_preguntas.json')
