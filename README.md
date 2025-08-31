<<<<<<< Updated upstream
# Pokémon Rebalancing Tool

An interactive, web-based application for editing and rebalancing Pokémon stats, types, and abilities. This tool is designed for Pokémon enthusiasts, fan game creators, and ROM hackers to experiment with changes, save their work, and export complete datasets for use in their own projects.

![Tool Screenshot](https://i.imgur.com/example.png) <!-- It's recommended to replace this with an actual screenshot of your tool -->

---

## Key Features

-   **Interactive Editor**: A clean, three-column interface to view original Pokémon data and input your custom changes.
-   **Complete Pokémon Database**: Includes all official Pokémon, including Mega Evolutions, regional forms, and other variants.
-   **Real-time Calculations**: The Base Stat Total (BST) for your edited Pokémon is calculated and displayed instantly as you type.
-   **Conditional Formatting**:
    -   Individual stats and the BST are color-coded to reflect their competitive tier.
    -   Pokémon types are displayed with their official, distinct colors for easy recognition.
-   **Session Management**:
    -   **Upload Custom Data**: Load a previously saved `custom_pokemon.json` file to resume a rebalancing session or collaborate with others.
    -   **Multiple Export Options**:
        1.  **Download Custom JSON**: Save only your modified Pokémon as a lightweight "patch" file.
        2.  **Download Merged Data**: Export the complete Pokémon dataset with your custom changes applied.
        3.  **Download Base Data**: Get a clean copy of the original dataset.
-   **Local & Private**: The entire application runs in your browser and requires no internet connection after the initial setup. All your data stays on your machine.

---

## Project Structure

The project is organized into a simple, clean folder structure.

```
/Pokemon_Rebalancing_Project/
|
|-- script/
|   |-- pokeeditor.js        # The main application logic
|
|-- styles/
|   |-- pokeeditor.css       # All visual styling for the app
|
|-- index.html               # The main HTML file you open
|-- pokemon_cache.json       # The database of all Pokémon
|
|-- (Optional Utilities)/
|   |-- generate_cache.py    # Python script to generate/update the cache
|   |-- export_to_excel.py   # Python script to export JSON to a formatted Excel file
```

---

## Setup & Installation

Follow these steps to get the tool running on your local machine.

### 1. Generate the Pokémon Database (One-Time Setup)

The application requires the `pokemon_cache.json` file to function. If you don't have this file, you must generate it.

-   **Prerequisites**: Ensure you have Python 3 installed.
-   **Install Libraries**: Open your terminal or command prompt and run:
    ```bash
    pip install pandas requests openpyxl
    ```
-   **Run the Script**: Navigate to the `(Optional Utilities)` folder and run the data generation script:
    ```bash
    python generate_cache.py
    ```
    This will create the `pokemon_cache.json` file in your main project directory. This process only needs to be done once.

### 2. Run the Web Application

The application needs to be served by a local web server for the browser to allow it to load the JSON file.

-   **Start the Server**: Open your terminal in the **root** of the project folder (the one containing `index.html`) and run Python's built-in web server:
    ```bash
    python -m http.server
    ```
-   **Open the App**: Open your web browser and navigate to the following address:
    [http://localhost:8000](http://localhost:8000)

The Pokémon Rebalancing Tool should now be fully functional.

---

## How to Use

-   **Select a Pokémon**: Use the main dropdown to choose a Pokémon to edit. The list includes all base Pokémon and any custom versions you have loaded or created.
-   **Edit Data**: Fill in any of the fields in the "Edited" column. Any field left blank will automatically keep its original value when you commit the changes.
-   **Commit Changes**: Click the "Commit Changes" button to save your modifications. This will add the Pokémon to the "Custom Pokémon List" on the right, or update it if it's already there.
-   **Manage Data**: Use the buttons on the right to upload a custom JSON file, or download your custom changes, the full merged dataset, or the original base data.
=======
# Pokémon Rebalancing Tool

A comprehensive tool for rebalancing Pokémon stats, types, and abilities for ROM hacking projects using Hex Maniac Advance (HMA).

## 📁 Directory Structure

The project is organized into the following directories:

### `python_scripts/`
Contains all Python scripts for data processing and generation:
- `generate_cache.py` - Generates Pokémon cache from PokéAPI
- `export_to_excel.py` - Exports data to Excel format
- `json_to_hma_dynamic.py` - Generates TFL files from custom JSON data
- `validate_tfl.py` - Validates TFL file integrity
- `diagnose_tfl.py` - Diagnoses TFL parsing issues
- `detailed_comparison.py` - Compares different TFL formats
- `generate_from_original.py` - Generates TFL from original data
- `generate_from_template.py` - Generates TFL from template
- `generate_hma_format.py` - Generates HMA internal table format
- `analyze_working_format.py` - Analyzes working HMA formats

### `json_files/`
Contains JSON data files:
- `custom_pokemon.json` - Your custom Pokémon modifications
- `pokemon_cache.json` - Cached Pokémon data from PokéAPI
- `pokemon_base_data.json` - Base Pokémon statistics

### `tfl_files/`
Contains Table Format Language (TFL) files:
- `balance_patch_original.tfl` - Original TFL format
- `balance_patch_fixed.tfl` - Fixed TFL format
- `pokemon_stats_temp.tfl` - Temporary TFL from HMA paste
- `pokemon_stats_corrected.tfl` - Corrected TFL format
- `test_format*.tfl` - Various test TFL formats

### `txt_files/`
Contains text-based data files:
- `pokemon.stats.txt` - Original Pokémon stats in TFL format
- `hma_pokemon_table.txt` - HMA internal table format (correct format for HMA)
- `balance_patch.txt` - Balance patch in text format
- `validation_report.txt` - TFL validation reports
- `detailed_comparison_report.txt` - Detailed format comparison reports

### `excel_files/`
Contains Excel spreadsheet files:
- `Pokemon_Stat_Editor_All_Forms.xlsx` - Complete Pokémon editor spreadsheet
- `pokestateditor.xslx.xlsx` - Pokémon state editor

## 🚀 Quick Start

1. **Load your custom modifications**:
   ```bash
   cd python_scripts
   python generate_cache.py
   ```

2. **Generate HMA-compatible data** (recommended approach):
   ```bash
   python generate_hma_format.py
   ```
   This creates `txt_files/hma_pokemon_table.txt` in HMA's internal format.

3. **Use in Hex Maniac Advance**:
   - Open your ROM in HMA
   - Navigate to the Pokemon Stats table
   - Use HMA's table editor or scripting system to apply changes

## ⚠️ Important Notes

- **HMA doesn't use TFL format for pasting** - It uses its own internal table format
- The `hma_pokemon_table.txt` file contains the correct format for HMA
- TFL files are for reference and debugging purposes
- Always validate your data before applying to ROMs

## 🔧 Development

To modify Pokémon data, edit `json_files/custom_pokemon.json` and regenerate the output files.

## 📝 File Descriptions

- **TFL Files**: Table Format Language files (for reference/debugging)
- **HMA Table Format**: Internal format that HMA actually uses
- **JSON Files**: Data storage and configuration
- **Python Scripts**: Data processing and generation tools
- **Excel Files**: User-friendly spreadsheet interfaces

## 🐛 Troubleshooting

If you encounter issues:
1. Check the validation reports in `txt_files/`
2. Use the diagnostic scripts in `python_scripts/`
3. Compare with original data in `txt_files/pokemon.stats.txt`
>>>>>>> Stashed changes
