# ROM Data Recovery Guide

## 🚨 Emergency Recovery: Missing custom_pokemon.json

Your `custom_pokemon.json` file was lost during git management, but we have a recovery plan! This guide will help you extract your Pokémon data from your existing ROM patch and recreate the missing file.

## 🎯 Recovery Strategy

### Option 1: Extract from ROM Patch (RECOMMENDED)
Use the `extract_rom_data.py` script to parse your existing ROM patch data and recreate `custom_pokemon.json`.

### Option 2: Validate and Compare
Use the `validate_rom_data.py` script to compare ROM data with any remaining custom data and identify what needs to be restored.

## 📋 Step-by-Step Recovery Process

### Step 1: Prepare Your ROM Patch Data
1. **Open your existing ROM patch** (the one that has your old changes)
2. **Copy the Pokémon data** from the patch
3. **Save it to a text file** (e.g., `rom_patch_data.txt`)
4. **Note the format** - it could be:
   - HMA internal format: `[hp. attack. def. speed. spatk. spdef. ...]`
   - CSV format: `Name, HP, Attack, Defense, Speed, SpAtk, SpDef, Type1, Type2`
   - TSV format: `Name\tHP\tAttack\tDefense\tSpeed\tSpAtk\tSpDef\tType1\tType2`
   - Space-separated: `Name HP Attack Defense Speed SpAtk SpDef Type1 Type2`

### Step 2: Run the Recovery Script
```bash
# Option 1: Use default filename (rom_patch_data.txt)
python python_scripts/extract_rom_data.py

# Option 2: Specify your own filename
python python_scripts/extract_rom_data.py your_patch_data.txt
```

**What this script does:**
- Reads ROM patch data from a text file
- Automatically detects the format
- Extracts Pokémon names, stats, and types
- Creates a properly formatted `custom_pokemon.json`
- Backs up the current incomplete file

**Input file preparation:**
- Create a text file (e.g., `rom_patch_data.txt`)
- Copy your ROM patch data into it
- Save the file in the same directory as the script
- The script will automatically read and process it

### Step 3: Verify the Recovery
1. **Check the generated file**: `json_files/custom_pokemon.json`
2. **Verify accuracy**: Ensure the stats match your intended changes
3. **Run validation**: Use `validate_rom_data.py` to check for discrepancies

## 🔧 Alternative: Manual Data Entry

If the automatic extraction doesn't work perfectly, you can manually recreate the file:

### Basic Structure
```json
{
  "PokemonName": {
    "Name": "PokemonName",
    "HP": 100,
    "Attack": 120,
    "Defense": 80,
    "Speed": 90,
    "Sp Atk": 110,
    "Sp Def": 85,
    "Type 1": "Fire",
    "Type 2": "Fighting",
    "BST": 585
  }
}
```

### Required Fields
- **Name**: Pokémon name (exactly as it appears in the game)
- **HP**: Hit Points base stat
- **Attack**: Physical Attack base stat
- **Defense**: Physical Defense base stat
- **Speed**: Speed base stat
- **Sp Atk**: Special Attack base stat
- **Sp Def**: Special Defense base stat
- **Type 1**: Primary type
- **Type 2**: Secondary type (or `null` if none)
- **BST**: Base Stat Total (automatically calculated)

## 📊 Data Format Examples

### HMA Internal Format (for HMA table generation)
```
[100. 120. 80. 90. 110. 85. Fire.data.pokemon.type.names Fighting.data.pokemon.type.names ...]
```

### Clean JSON Format (for frontend editing)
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

### CSV Format (for import)
```
Charizard, 78, 84, 78, 100, 109, 85, Fire, Flying
```

### TSV Format (for import)
```
Charizard	78	84	78	100	109	85	Fire	Flying
```

### Space-Separated Format (for import)
```
Charizard 78 84 78 100 109 85 Fire Flying
```

## 🔄 Format Conversion

The system automatically handles conversion between formats:

1. **Input Formats** → **Clean JSON** (frontend-compatible)
   - Removes HMA-specific formatting
   - Cleans special characters
   - Standardizes field names

2. **Clean JSON** → **HMA Table Format** (for ROM editing)
   - Adds HMA references (`.data.pokemon.type.names`)
   - Formats for HMA's internal table system
   - Maintains compatibility with HMA tools

## 🚀 After Recovery

Once you've recreated `custom_pokemon.json`:

1. **Generate HMA format**: `python python_scripts/generate_hma_format.py`
2. **Create reference documents**: `python python_scripts/generate_hma_reference.py`
3. **Create comparison template**: `python python_scripts/create_hma_comparison.py`
4. **Test the workflow**: Use the generated documents for manual editing

## 🆘 Troubleshooting

### Script Can't Parse Data
- **Check format**: Ensure the data follows one of the supported patterns
- **Clean data**: Remove any extra formatting or headers
- **Try different formats**: Copy from different sources (HMA, patch files, etc.)

### Missing Pokémon
- **Verify source**: Ensure your ROM patch contains all the Pokémon you modified
- **Check names**: Pokémon names must match exactly (case-sensitive)
- **Manual entry**: Add missing Pokémon manually to the JSON file

### Incorrect Stats
- **Double-check source**: Verify the stats in your ROM patch
- **Compare with original**: Use the original game stats as a reference
- **Test in-game**: Apply changes and test to ensure they work correctly

## 📁 File Locations

- **Recovery Script**: `python_scripts/extract_rom_data.py`
- **Validation Script**: `python_scripts/validate_rom_data.py`
- **Output File**: `json_files/custom_pokemon.json`
- **Backup Files**: `json_files/custom_pokemon.json.backup_YYYYMMDD_HHMMSS`

## 🎮 Next Steps

After successful recovery:

1. **Test the data**: Ensure all Pokémon have correct stats and types
2. **Generate HMA format**: Create the HMA-compatible table
3. **Use reference documents**: Follow the manual editing workflow
4. **Apply to ROM**: Use HMA to apply your changes
5. **Test in-game**: Verify everything works as expected

## 💡 Pro Tips

- **Keep backups**: Always backup your `custom_pokemon.json` after making changes
- **Version control**: Consider using git for your custom data files
- **Documentation**: Keep notes on what changes you made and why
- **Testing**: Test changes incrementally to isolate any issues

---

**Status**: Ready for ROM data recovery
**Priority**: HIGH - Recover missing custom Pokémon data
**Next Action**: Run `extract_rom_data.py` with your ROM patch data
