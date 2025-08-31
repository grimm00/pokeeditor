#!/usr/bin/env python3
"""
Generate HMA Reference Document

This script creates a reference document that can be used to:
1. Manually verify data when pasting into HMA
2. Identify discrepancies between expected and actual values
3. Provide a clean format for manual editing

The reference includes:
- Expected values from our custom data
- HMA format template
- Validation notes
"""

import json
import os
from datetime import datetime

def load_custom_pokemon():
    """Load custom Pokémon data from JSON file."""
    try:
        with open("json_files/custom_pokemon.json", 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print("Warning: custom_pokemon.json not found. Creating empty reference.")
        return {}

def load_original_stats():
    """Load original Pokémon stats for comparison."""
    try:
        with open("txt_files/pokemon.stats.txt", 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print("Warning: pokemon.stats.txt not found.")
        return ""

def generate_reference_document():
    """Generate the HMA reference document."""
    
    # Load data
    custom_pokemon = load_custom_pokemon()
    original_stats = load_original_stats()
    
    # Create output directory if it doesn't exist
    os.makedirs("mds", exist_ok=True)
    
    # Generate reference content
    reference_content = f"""# HMA Reference Document
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Overview
This document serves as a reference for manually editing Pokémon data in Hex Maniac Advance (HMA).
It contains expected values and HMA format information to help identify and correct discrepancies.

## HMA Table Format
HMA uses its own internal table format with references to data structures:

```
[hp. attack. def. speed. spatk. spdef. type1 type2 catchRate. baseExp. evs:|t|hp:|atk:|def:|spd:|spatk:|spdef: item1:data.items.stats item2:data.items.stats genderratio. steps2hatch. basehappiness. growthrate. egg1.egggroups egg2.egggroups ability1.data.abilities.names ability2.data.abilities.names runrate. unknown. padding:]
```

### Column Meanings
1. **hp** - Hit Points base stat
2. **attack** - Attack base stat  
3. **def** - Defense base stat
4. **speed** - Speed base stat
5. **spatk** - Special Attack base stat
6. **spdef** - Special Defense base stat
7. **type1** - Primary type (e.g., `Grass.data.pokemon.type.names`)
8. **type2** - Secondary type (e.g., `Poison.data.pokemon.type.names`)
9. **catchRate** - Catch rate value
10. **baseExp** - Base experience value
11. **evs** - EV yield format: `|t|hp:|atk:|def:|spd:|spatk:|spdef:`
12. **item1** - Primary held item (e.g., `item1:data.items.stats`)
13. **item2** - Secondary held item (e.g., `item2:data.items.stats`)
14. **genderratio** - Gender ratio percentage
15. **steps2hatch** - Steps to hatch egg
16. **basehappiness** - Base happiness value
17. **growthrate** - Growth rate category
18. **egg1** - Primary egg group (e.g., `egg1.egggroups`)
19. **egg2** - Secondary egg group (e.g., `egg2.egggroups`)
20. **ability1** - Primary ability (e.g., `ability1.data.abilities.names`)
21. **ability2** - Secondary ability (e.g., `ability2.data.abilities.names`)
22. **runrate** - Run rate value
23. **unknown** - Unknown field
24. **padding** - Padding field

## Custom Pokémon Data
The following Pokémon have been modified from their base stats:

"""
    
    # Add custom Pokémon data
    if custom_pokemon:
        for pokemon_name, data in custom_pokemon.items():
            reference_content += f"""
### {pokemon_name}
- **Base Stats**: HP: {data.get('hp', 'N/A')}, Atk: {data.get('attack', 'N/A')}, Def: {data.get('defense', 'N/A')}, Spd: {data.get('speed', 'N/A')}, SpAtk: {data.get('sp_attack', 'N/A')}, SpDef: {data.get('sp_defense', 'N/A')}
- **Types**: {data.get('type1', 'N/A')} / {data.get('type2', 'N/A')}
- **Abilities**: {data.get('ability1', 'N/A')} / {data.get('ability2', 'N/A')}
- **Catch Rate**: {data.get('catch_rate', 'N/A')}
- **Base Experience**: {data.get('base_experience', 'N/A')}
- **EV Yields**: HP: {data.get('ev_yield_hp', 'N/A')}, Atk: {data.get('ev_yield_attack', 'N/A')}, Def: {data.get('ev_yield_defense', 'N/A')}, Spd: {data.get('ev_yield_speed', 'N/A')}, SpAtk: {data.get('ev_yield_sp_attack', 'N/A')}, SpDef: {data.get('ev_yield_sp_defense', 'N/A')}
- **Items**: {data.get('item1', 'N/A')} / {data.get('item2', 'N/A')}
- **Gender Ratio**: {data.get('gender_ratio', 'N/A')}
- **Steps to Hatch**: {data.get('steps_to_hatch', 'N/A')}
- **Base Happiness**: {data.get('base_happiness', 'N/A')}
- **Growth Rate**: {data.get('growth_rate', 'N/A')}
- **Egg Groups**: {data.get('egg_group1', 'N/A')} / {data.get('egg_group2', 'N/A')}
- **Run Rate**: {data.get('run_rate', 'N/A')}

**Expected HMA Format:**
```
[{data.get('hp', '0')}. {data.get('attack', '0')}. {data.get('defense', '0')}. {data.get('speed', '0')}. {data.get('sp_attack', '0')}. {data.get('sp_defense', '0')}. {data.get('type1', 'Normal')}.data.pokemon.type.names {data.get('type2', 'Normal')}.data.pokemon.type.names catchRate. baseExp. evs:|t|hp:{data.get('ev_yield_hp', '0')}:|atk:{data.get('ev_yield_attack', '0')}:|def:{data.get('ev_yield_defense', '0')}:|spd:{data.get('ev_yield_speed', '0')}:|spatk:{data.get('ev_yield_sp_attack', '0')}:|spdef:{data.get('ev_yield_sp_defense', '0')}: item1:data.items.stats item2:data.items.stats {data.get('gender_ratio', '50')}. {data.get('steps_to_hatch', '5120')}. {data.get('base_happiness', '70')}. {data.get('growth_rate', 'Medium Fast')}. {data.get('egg_group1', 'Monster')}.egggroups {data.get('egg_group2', 'Monster')}.egggroups {data.get('ability1', 'Overgrow')}.data.abilities.names {data.get('ability2', 'Overgrow')}.data.abilities.names {data.get('run_rate', '0')}. unknown. padding:]
```
"""
    else:
        reference_content += "No custom Pokémon data found.\n"
    
    # Add workflow instructions
    reference_content += """
## Workflow for Manual Editing

### Step 1: Generate HMA-Compatible Data
Run `python3 python_scripts/generate_hma_format.py` to create `txt_files/hma_pokemon_table.txt`

### Step 2: Copy Data FROM HMA
1. Open HMA and load your ROM
2. Navigate to the Pokémon stats table
3. Copy the data FROM HMA (not paste into it)
4. Save this data to a file for comparison

### Step 3: Compare and Identify Discrepancies
1. Compare the HMA data with our expected values
2. Note any differences in:
   - Base stats
   - Types
   - Abilities
   - Other fields

### Step 4: Manual Correction
1. Edit the data directly in HMA
2. Use this reference document to verify correct values
3. Test changes in-game to ensure they work as expected

## Validation Notes

### Type Combinations
- Some type combinations may be "impossible" in the original games
- For ROM hacking, these are allowed and should not be flagged as errors
- Focus on ensuring the type names are correctly referenced

### Ability Numbers
- HMA uses internal ability numbering that may differ from external references
- The "Stench" ability issue (ability #1) is a known HMA quirk
- Verify ability assignments in-game rather than relying solely on numbers

### EV Yields
- EV yields should be small numbers (typically 0-3)
- Format: `|t|hp:X:|atk:Y:|def:Z:|spd:A:|spatk:B:|spdef:C:`
- Where X, Y, Z, A, B, C are the EV yield values

## Troubleshooting

### Common Issues
1. **Column Misalignment**: Ensure all fields are properly separated
2. **Missing Data**: Check that all required fields are present
3. **Invalid References**: Verify that type/ability/item references exist in HMA
4. **Format Errors**: Ensure proper spacing and punctuation

### When Things Go Wrong
1. Compare with the original `pokemon.stats.txt` file
2. Check the `txt_files/validation_report.txt` for specific errors
3. Use HMA's built-in validation tools
4. Test changes incrementally to isolate issues

## File Locations
- **Custom Data**: `json_files/custom_pokemon.json`
- **HMA Format**: `txt_files/hma_pokemon_table.txt`
- **Original Stats**: `txt_files/pokemon.stats.txt`
- **Validation Report**: `txt_files/validation_report.txt`
- **This Reference**: `mds/HMA_REFERENCE.md`

---
*This document is automatically generated. Update the source data and regenerate for changes.*
"""
    
    # Write the reference document
    output_file = "mds/HMA_REFERENCE.md"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(reference_content)
    
    print(f"HMA Reference document generated: {output_file}")
    print(f"Contains {len(custom_pokemon)} custom Pokémon entries")
    
    return output_file

if __name__ == "__main__":
    generate_reference_document()
