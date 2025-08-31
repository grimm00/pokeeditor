# Pokémon Rebalancing Tool

A comprehensive tool for rebalancing Pokémon stats, types, and abilities for ROM hacking projects using Hex Maniac Advance (HMA). This tool provides both a web-based frontend for editing Pokémon data and Python scripts for generating HMA-compatible output files.

## 🎯 Key Features

- **Web-based Frontend**: Interactive editor for modifying Pokémon stats, types, and abilities
- **HMA Integration**: Generates data in Hex Maniac Advance's internal table format
- **Complete Pokémon Database**: Includes all official Pokémon with base statistics
- **Real-time BST Calculation**: Base Stat Total updates automatically as you edit
- **Data Export**: Multiple export options for different use cases
- **Local & Private**: Runs entirely in your browser with no internet connection required

## 📁 Project Structure

The project is organized into clean, logical directories:

### `json_files/`
Core data files for the application:
- `custom_pokemon.json` - Your custom Pokémon modifications (frontend-ready)
- `pokemon_cache.json` - Complete Pokémon database from PokéAPI
- `pokemon_base_data.json` - Base Pokémon statistics

### `python_scripts/`
Essential Python scripts for data processing:
- `generate_cache.py` - Generates Pokémon cache from PokéAPI
- `generate_balance_patch.py` - Creates HMA-compatible balance patches
- `extract_rom_data.py` - Extracts data from ROM patches
- `export_to_excel.py` - Exports data to Excel format
- `run_script.py` - Interactive script runner

### `script/`
Frontend JavaScript files:
- `pokeeditor.js` - Main application logic and UI interactions

### `styles/`
Visual styling:
- `pokeeditor.css` - All visual styling for the web application

### `txt_files/`
Text-based data files:
- `pokemon.stats.backup_20250831_003547.txt` - Original Pokémon stats backup
- `hma_pokemon_table.txt` - HMA internal table format

### `tfl_files/`
Table Format Language files:
- `balance_patch.tfl` - Your working balance patch

### Root Files
- `index.html` - Main web application page
- `OG.js` - Reference JavaScript implementation
- `abilities.names.txt` - Ability name to number mapping
- `rom_patch_data.txt` - Your ROM patch data
- `plan.txt` - Project roadmap and notes

## 🚀 Quick Start

### 1. Setup the Web Frontend

1. **Start a local web server**:
   ```bash
   python -m http.server
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:8000
   ```

3. **Load your custom data**: Use the upload button to load your `custom_pokemon.json` file

### 2. Generate HMA-Compatible Data

1. **Navigate to the python_scripts directory**:
   ```bash
   cd python_scripts
   ```

2. **Generate a balance patch**:
   ```bash
   python generate_balance_patch.py
   ```

3. **Use the output in HMA**: The generated files can be pasted directly into Hex Maniac Advance

## 🔧 How to Use

### Web Frontend
- **Select Pokémon**: Use the dropdown to choose a Pokémon to edit
- **Edit Data**: Modify stats, types, and abilities in the "Edited" column
- **Commit Changes**: Click "Commit Changes" to save modifications
- **Export Data**: Download your custom changes as JSON

### Python Scripts
- **Data Generation**: Use `generate_cache.py` to update the Pokémon database
- **HMA Output**: Use `generate_balance_patch.py` to create ROM-compatible patches
- **Data Extraction**: Use `extract_rom_data.py` to recover data from existing patches

## 📊 Data Format

### Frontend JSON Structure
```json
{
  "PokemonName": {
    "Name": "PokemonName",
    "Type 1": "Fire",
    "Type 2": null,
    "Ability 1": "Blaze",
    "Ability 2": null,
    "Hidden Ability": "Solar Power",
    "HP": 39,
    "Attack": 52,
    "Defense": 43,
    "Sp Atk": 60,
    "Sp Def": 50,
    "Speed": 65,
    "BST": 309
  }
}
```

### HMA Table Format
The tool generates data in HMA's internal table format, which can be pasted directly into the ROM editor.

## ⚠️ Important Notes

- **HMA Compatibility**: The tool generates data in HMA's internal format, not TFL format
- **Data Validation**: Always validate your data before applying to ROMs
- **Backup**: Keep backups of your original ROM and custom data
- **Field Names**: The frontend expects specific field names (e.g., "Type 1", "Ability 1")

## 🐛 Troubleshooting

### Common Issues
1. **Frontend not loading**: Ensure you're running a local web server
2. **BST showing as "undefined"**: Check that all stat fields have numeric values
3. **HMA paste issues**: Verify the data format matches HMA's expectations

### Getting Help
1. Check the validation reports in generated files
2. Use the diagnostic scripts in `python_scripts/`
3. Compare with original data in backup files

## 🔄 Development Workflow

1. **Edit Pokémon** using the web frontend
2. **Save changes** to `custom_pokemon.json`
3. **Generate patches** using Python scripts
4. **Apply to ROM** using Hex Maniac Advance
5. **Test and iterate** as needed

## 📝 License

This project is for educational and personal use. Please respect the intellectual property of Pokémon and related franchises.

---

**Note**: This tool is designed for learning and personal ROM hacking projects. Always ensure you have the right to modify the ROMs you're working with.
