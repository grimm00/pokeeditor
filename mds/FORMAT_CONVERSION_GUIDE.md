# Format Conversion Guide

## Overview
This guide explains how the Pokémon editing system handles format conversion between different data representations, ensuring compatibility with both frontend editing tools and HMA ROM hacking tools.

## 🔄 Two-Way Format Conversion

### 1. Input → Clean JSON (Frontend-Compatible)
**Purpose**: Create clean, standardized JSON for frontend editing tools

**What Gets Cleaned**:
- HMA-specific references (`.data.pokemon.type.names`)
- Special characters (`#`, `+`, `~`)
- Table formatting artifacts
- Inconsistent field naming

**Input Formats Supported**:
- HMA internal format: `[hp. attack. def. speed. spatk. spdef. ...]`
- CSV: `Name, HP, Attack, Defense, Speed, SpAtk, SpDef, Type1, Type2`
- TSV: `Name\tHP\tAttack\tDefense\tSpeed\tSpAtk\tSpDef\tType1\tType2`
- Space-separated: `Name HP Attack Defense Speed SpAtk SpDef Type1 Type2`

**Output Format**:
```json
{
  "Charizard": {
    "Name": "Charizard",
    "HP": 78,
    "Attack": 84,
    "Defense": 78,
    "Speed": 100,
    "Sp Atk": 109,
    "Sp Def": 85,
    "Type 1": "Fire",
    "Type 2": "Flying",
    "BST": 534
  }
}
```

### 2. Clean JSON → HMA Table Format (ROM-Compatible)
**Purpose**: Generate HMA-compatible table data for ROM editing

**What Gets Added**:
- HMA type references: `Fire.data.pokemon.type.names`
- HMA table structure: `[hp. attack. def. speed. spatk. spdef. ...]`
- HMA field references: `item1:data.items.stats`
- EV yield format: `evs:|t|hp:2:|atk:0:|def:0:|spd:0:|spatk:0:|spdef:0:`

**Output Format**:
```
# Charizard
[78. 84. 78. 100. 109. 85. Fire.data.pokemon.type.names Flying.data.pokemon.type.names catchRate. baseExp. evs:|t|hp:0:|atk:0:|def:0:|spd:0:|spatk:3:|spdef:0: item1:data.items.stats item2:data.items.stats genderratio. steps2hatch. basehappiness. growthrate. egg1.egggroups egg2.egggroups ability1.data.abilities.names ability2.data.abilities.names runrate. unknown. padding:]
```

## 🛠️ Scripts That Handle Conversion

### `extract_rom_data.py` - Input → Clean JSON
- **Input**: ROM patch data from text file (various formats)
- **Output**: Clean `custom_pokemon.json`
- **Cleaning**: Removes HMA formatting, special characters
- **Use Case**: Recovering lost data, importing from patches
- **Usage**: `python extract_rom_data.py [filename]` or `python extract_rom_data.py` (uses `rom_patch_data.txt`)

### `generate_hma_format.py` - Clean JSON → HMA Table
- **Input**: Clean `custom_pokemon.json`
- **Output**: HMA-compatible table format
- **Enhancement**: Adds HMA references and formatting
- **Use Case**: Creating data for HMA ROM editing

## 📋 Field Name Mapping

| Frontend JSON | HMA Table | Description |
|---------------|-----------|-------------|
| `HP` | `hp` | Hit Points base stat |
| `Attack` | `attack` | Physical Attack base stat |
| `Defense` | `defense` | Physical Defense base stat |
| `Speed` | `speed` | Speed base stat |
| `Sp Atk` | `sp_attack` | Special Attack base stat |
| `Sp Def` | `sp_defense` | Special Defense base stat |
| `Type 1` | `type1` | Primary type |
| `Type 2` | `type2` | Secondary type |

## 🔧 Technical Implementation

### Cleaning Functions
```python
def clean_pokemon_name(name):
    """Remove HMA formatting and special characters"""
    clean_name = name.replace('.data.pokemon.stats', '')
    clean_name = clean_name.replace('#', '').replace('+', '').replace('~', '')
    return ' '.join(clean_name.split())

def clean_type_name(type_name):
    """Remove HMA type references"""
    if '.data.pokemon.type.names' in type_name:
        return type_name.replace('.data.pokemon.type.names', '')
    return type_name
```

### HMA Format Generation
```python
# Convert clean JSON to HMA format
hma_row = f"[{hp}. {attack}. {defense}. {speed}. {sp_attack}. {sp_defense}. {type1}.data.pokemon.type.names {type2}.data.pokemon.type.names ...]"
```

## 📊 Data Flow Example

### Step 1: Import ROM Data
```
Input: [78. 84. 78. 100. 109. 85. Fire.data.pokemon.type.names Flying.data.pokemon.type.names ...]
```

### Step 2: Clean for Frontend
```json
{
  "Charizard": {
    "Name": "Charizard",
    "HP": 78,
    "Attack": 84,
    "Defense": 78,
    "Speed": 100,
    "Sp Atk": 109,
    "Sp Def": 85,
    "Type 1": "Fire",
    "Type 2": "Flying",
    "BST": 534
  }
}
```

### Step 3: Generate HMA Format
```
Output: [78. 84. 78. 100. 109. 85. Fire.data.pokemon.type.names Flying.data.pokemon.type.names ...]
```

## ✅ Benefits of This Approach

1. **Frontend Compatibility**: Clean JSON works with any editing tool
2. **HMA Compatibility**: Proper format for ROM editing
3. **Data Integrity**: No loss of information during conversion
4. **Flexibility**: Support for multiple input formats
5. **Maintainability**: Clear separation of concerns

## 🚨 Important Notes

- **Field Names**: The system handles both `HP`/`hp` and `Type 1`/`type1` formats
- **Special Characters**: HMA-specific formatting is automatically added/removed
- **Data Validation**: Both formats maintain the same statistical values
- **Backward Compatibility**: Existing JSON files continue to work

## 🔄 Workflow Summary

1. **Import**: Use `extract_rom_data.py` to convert ROM data → Clean JSON
2. **Edit**: Use frontend tools to modify the clean JSON
3. **Export**: Use `generate_hma_format.py` to convert Clean JSON → HMA Table
4. **Apply**: Use HMA to apply the changes to your ROM

---

**Status**: Format conversion system fully implemented
**Compatibility**: Frontend tools + HMA ROM editing tools
**Next Step**: Use the recovery scripts to restore your data
