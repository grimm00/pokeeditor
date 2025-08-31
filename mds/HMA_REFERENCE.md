# HMA Reference Document
Generated on: 2025-08-30 20:56:07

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


### Bulbasaur
- **Base Stats**: HP: N/A, Atk: N/A, Def: N/A, Spd: N/A, SpAtk: N/A, SpDef: N/A
- **Types**: N/A / N/A
- **Abilities**: N/A / N/A
- **Catch Rate**: N/A
- **Base Experience**: N/A
- **EV Yields**: HP: N/A, Atk: N/A, Def: N/A, Spd: N/A, SpAtk: N/A, SpDef: N/A
- **Items**: N/A / N/A
- **Gender Ratio**: N/A
- **Steps to Hatch**: N/A
- **Base Happiness**: N/A
- **Growth Rate**: N/A
- **Egg Groups**: N/A / N/A
- **Run Rate**: N/A

**Expected HMA Format:**
```
[0. 0. 0. 0. 0. 0. Normal.data.pokemon.type.names Normal.data.pokemon.type.names catchRate. baseExp. evs:|t|hp:0:|atk:0:|def:0:|spd:0:|spatk:0:|spdef:0: item1:data.items.stats item2:data.items.stats 50. 5120. 70. Medium Fast. Monster.egggroups Monster.egggroups Overgrow.data.abilities.names Overgrow.data.abilities.names 0. unknown. padding:]
```

### Charmander
- **Base Stats**: HP: N/A, Atk: N/A, Def: N/A, Spd: N/A, SpAtk: N/A, SpDef: N/A
- **Types**: N/A / N/A
- **Abilities**: N/A / N/A
- **Catch Rate**: N/A
- **Base Experience**: N/A
- **EV Yields**: HP: N/A, Atk: N/A, Def: N/A, Spd: N/A, SpAtk: N/A, SpDef: N/A
- **Items**: N/A / N/A
- **Gender Ratio**: N/A
- **Steps to Hatch**: N/A
- **Base Happiness**: N/A
- **Growth Rate**: N/A
- **Egg Groups**: N/A / N/A
- **Run Rate**: N/A

**Expected HMA Format:**
```
[0. 0. 0. 0. 0. 0. Normal.data.pokemon.type.names Normal.data.pokemon.type.names catchRate. baseExp. evs:|t|hp:0:|atk:0:|def:0:|spd:0:|spatk:0:|spdef:0: item1:data.items.stats item2:data.items.stats 50. 5120. 70. Medium Fast. Monster.egggroups Monster.egggroups Overgrow.data.abilities.names Overgrow.data.abilities.names 0. unknown. padding:]
```

### Squirtle
- **Base Stats**: HP: N/A, Atk: N/A, Def: N/A, Spd: N/A, SpAtk: N/A, SpDef: N/A
- **Types**: N/A / N/A
- **Abilities**: N/A / N/A
- **Catch Rate**: N/A
- **Base Experience**: N/A
- **EV Yields**: HP: N/A, Atk: N/A, Def: N/A, Spd: N/A, SpAtk: N/A, SpDef: N/A
- **Items**: N/A / N/A
- **Gender Ratio**: N/A
- **Steps to Hatch**: N/A
- **Base Happiness**: N/A
- **Growth Rate**: N/A
- **Egg Groups**: N/A / N/A
- **Run Rate**: N/A

**Expected HMA Format:**
```
[0. 0. 0. 0. 0. 0. Normal.data.pokemon.type.names Normal.data.pokemon.type.names catchRate. baseExp. evs:|t|hp:0:|atk:0:|def:0:|spd:0:|spatk:0:|spdef:0: item1:data.items.stats item2:data.items.stats 50. 5120. 70. Medium Fast. Monster.egggroups Monster.egggroups Overgrow.data.abilities.names Overgrow.data.abilities.names 0. unknown. padding:]
```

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
