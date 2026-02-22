"""
Revert all text references from 2026 back to 2025 and use en-dashes where appropriate.
Ensures consistency in Abstract, Methodology, Distribution Table, and Criteria.
"""
import json

NOTEBOOK_PATH = "semantic_evolution_analysis.ipynb"

with open(NOTEBOOK_PATH, 'r', encoding='utf-8') as f:
    nb = json.load(f)

cells = nb['cells']
fixes = 0

# Define characters
EN_DASH = '–'
HYPHEN = '-'

for i, cell in enumerate(cells):
    if cell['cell_type'] == 'markdown':
        new_source = []
        changed = False
        for line in cell['source']:
            original = line
            
            # Fix Farsi ranges (revert 2026 and use en-dash)
            line = line.replace('۲۰۰۰-۲۰۲۶', f'۲۰۰۰{EN_DASH}۲۰۲۵')
            line = line.replace('۲۰۰۰-۲۰۲۵', f'۲۰۰۰{EN_DASH}۲۰۲۵')
            line = line.replace('۲۰۰۰ تا ۲۰۲۶', '۲۰۰۰ تا ۲۰۲۵')
            
            # Fix English ranges in Distribution Table and elsewhere
            # Revert 2026 to 2025 and use en-dash
            line = line.replace('2000-2026', f'2000{EN_DASH}2025')
            line = line.replace('2020-2026', f'2020{EN_DASH}2025')
            line = line.replace('2000-2025', f'2000{EN_DASH}2025')
            line = line.replace('2020-2025', f'2020{EN_DASH}2025')
            
            # Fix other ranges in table
            line = line.replace('2000-2004', f'2000{EN_DASH}2004')
            line = line.replace('2005-2009', f'2005{EN_DASH}2009')
            line = line.replace('2010-2014', f'2010{EN_DASH}2014')
            line = line.replace('2015-2019', f'2015{EN_DASH}2019')
            
            # Fixstandalone references
            line = line.replace('(2020-2026)', f'(2020{EN_DASH}2025)')
            line = line.replace('P5 (2020-2026)', f'P5 (2020{EN_DASH}2025)')
            
            if line != original:
                changed = True
            new_source.append(line)
        
        if changed:
            cell['source'] = new_source
            fixes += 1
            print(f"[FIX] Updated markdown cell {i}")

with open(NOTEBOOK_PATH, 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print(f"\n[DONE] Applied {fixes} fixes")
