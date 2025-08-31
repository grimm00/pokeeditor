#!/usr/bin/env python3
"""
Create HMA Comparison Document

This script helps create a comparison between:
1. Our expected values (from custom_pokemon.json)
2. What HMA actually contains (to be pasted from HMA)

This creates a template for manual comparison and discrepancy identification.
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
        print("Warning: custom_pokemon.json not found. Creating empty comparison.")
        return {}

def create_comparison_template():
    """Create a comparison template for manual data verification."""
    
    # Load data
    custom_pokemon = load_custom_pokemon()
    
    # Create output directory if it doesn't exist
    os.makedirs("mds", exist_ok=True)
    
    # Generate comparison content
    comparison_content = f"""# HMA Data Comparison Template
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Instructions
1. Copy data FROM HMA (not paste into it)
2. Paste the HMA data in the "HMA Actual" column below
3. Compare with our expected values
4. Note any discrepancies
5. Use this information to manually correct data in HMA

## Data Comparison Table

| Field | Expected Value | HMA Actual | Discrepancy? | Notes |
|-------|----------------|------------|--------------|-------|
"""
    
    # Add comparison rows for each custom Pokémon
    if custom_pokemon:
        for pokemon_name, data in custom_pokemon.items():
            comparison_content += f"""
## {pokemon_name}

| Field | Expected Value | HMA Actual | Discrepancy? | Notes |
|-------|----------------|------------|--------------|-------|
| **Pokemon Name** | {pokemon_name} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **HP Base Stat** | {data.get('hp', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Attack Base Stat** | {data.get('attack', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Defense Base Stat** | {data.get('defense', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Speed Base Stat** | {data.get('speed', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Sp. Atk Base Stat** | {data.get('sp_attack', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Sp. Def Base Stat** | {data.get('sp_defense', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Type 1** | {data.get('type1', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Type 2** | {data.get('type2', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Catch Rate** | {data.get('catch_rate', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Base Experience** | {data.get('base_experience', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **EV Yield HP** | {data.get('ev_yield_hp', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **EV Yield Attack** | {data.get('ev_yield_attack', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **EV Yield Defense** | {data.get('ev_yield_defense', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **EV Yield Speed** | {data.get('ev_yield_speed', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **EV Yield Sp. Atk** | {data.get('ev_yield_sp_attack', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **EV Yield Sp. Def** | {data.get('ev_yield_sp_defense', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Item 1** | {data.get('item1', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Item 2** | {data.get('item2', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Gender Ratio** | {data.get('gender_ratio', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Steps to Hatch** | {data.get('steps_to_hatch', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Base Happiness** | {data.get('base_happiness', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Growth Rate** | {data.get('growth_rate', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Egg Group 1** | {data.get('egg_group1', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Egg Group 2** | {data.get('egg_group2', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Ability 1** | {data.get('ability1', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Ability 2** | {data.get('ability2', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |
| **Run Rate** | {data.get('run_rate', 'N/A')} | [Paste from HMA] | ⬜ Yes ⬜ No | |

**Expected HMA Format:**
```
[{data.get('hp', '0')}. {data.get('attack', '0')}. {data.get('defense', '0')}. {data.get('speed', '0')}. {data.get('sp_attack', '0')}. {data.get('sp_defense', '0')}. {data.get('type1', 'Normal')}.data.pokemon.type.names {data.get('type2', 'Normal')}.data.pokemon.type.names catchRate. baseExp. evs:|t|hp:{data.get('ev_yield_hp', '0')}:|atk:{data.get('ev_yield_attack', '0')}:|def:{data.get('ev_yield_defense', '0')}:|spd:{data.get('ev_yield_speed', '0')}:|spatk:{data.get('ev_yield_sp_attack', '0')}:|spdef:{data.get('ev_yield_sp_defense', '0')}: item1:data.items.stats item2:data.items.stats {data.get('gender_ratio', '50')}. {data.get('steps_to_hatch', '5120')}. {data.get('base_happiness', '70')}. {data.get('growth_rate', 'Medium Fast')}. {data.get('egg_group1', 'Monster')}.egggroups {data.get('egg_group2', 'Monster')}.egggroups {data.get('ability1', 'Overgrow')}.data.abilities.names {data.get('ability2', 'Overgrow')}.data.abilities.names {data.get('run_rate', '0')}. unknown. padding:]
```

---
"""
    else:
        comparison_content += "No custom Pokémon data found.\n"
    
    # Add workflow instructions
    comparison_content += """
## Workflow Steps

### Step 1: Copy Data FROM HMA
1. Open HMA and load your ROM
2. Navigate to the Pokémon stats table
3. **Copy the data FROM HMA** (not paste into it)
4. Paste this data in the "HMA Actual" column above

### Step 2: Compare Values
1. Check each field against our expected values
2. Mark discrepancies with checkboxes
3. Note any patterns or systematic issues

### Step 3: Identify Root Causes
Common issues to look for:
- **Column misalignment**: Data shifted left/right
- **Missing fields**: Empty or placeholder values
- **Format differences**: HMA using different references
- **Data corruption**: Garbled or incorrect values

### Step 4: Manual Correction
1. Edit the data directly in HMA
2. Use our expected values as a guide
3. Test changes incrementally
4. Verify corrections in-game

## Tips for Accurate Comparison

### When Copying from HMA
- Copy the entire row, not just individual cells
- Include all fields and separators
- Note any visual formatting differences
- Check if HMA shows raw values or references

### When Comparing Values
- Focus on the data, not the formatting
- Remember that HMA may use internal references
- Some fields may have default/placeholder values
- EV yields should be small numbers (0-3)

### Common HMA References
- Types: `Grass.data.pokemon.type.names`
- Abilities: `Overgrow.data.abilities.names`
- Items: `item1:data.items.stats`
- Egg Groups: `Monster.egggroups`

## File Locations
- **Custom Data**: `json_files/custom_pokemon.json`
- **HMA Format**: `txt_files/hma_pokemon_table.txt`
- **This Template**: `mds/HMA_COMPARISON.md`
- **Reference Guide**: `mds/HMA_REFERENCE.md`

---
*This template is automatically generated. Update the source data and regenerate for changes.*
"""
    
    # Write the comparison template
    output_file = "mds/HMA_COMPARISON.md"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(comparison_content)
    
    print(f"HMA Comparison template generated: {output_file}")
    print(f"Contains comparison tables for {len(custom_pokemon)} custom Pokémon")
    
    return output_file

if __name__ == "__main__":
    create_comparison_template()
