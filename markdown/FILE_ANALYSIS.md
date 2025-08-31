# 📋 File Analysis & Cleanup Plan

## 🎯 **Essential Files (Keep These)**

### **Core Data Files**
- `json_files/custom_pokemon.json` - **ESSENTIAL** - Your custom Pokémon modifications
- `json_files/pokemon_cache.json` - **ESSENTIAL** - Base Pokémon data from PokéAPI
- `txt_files/pokemon.stats.txt` - **ESSENTIAL** - Original TFL format reference
- `txt_files/abilities.names.txt` - **ESSENTIAL** - Ability names for mapping

### **Core Scripts (Keep These)**
- `python_scripts/generate_cache.py` - **ESSENTIAL** - Generates Pokémon cache from PokéAPI
- `python_scripts/export_to_excel.py` - **ESSENTIAL** - Exports data to Excel for easy editing
- `python_scripts/generate_hma_format.py` - **ESSENTIAL** - Generates HMA internal table format (RECOMMENDED approach)
- `python_scripts/run_script.py` - **ESSENTIAL** - Script runner for easy navigation

### **Web App Files (Keep These)**
- `index.html` - **ESSENTIAL** - Web interface for editing
- `script/pokeeditor.js` - **ESSENTIAL** - Web app logic
- `styles/pokeeditor.css` - **ESSENTIAL** - Web app styling

### **Documentation (Keep These)**
- `README.md` - **ESSENTIAL** - Project documentation
- `ORGANIZATION_SUMMARY.md` - **ESSENTIAL** - Reorganization guide
- `run_tool.bat` - **ESSENTIAL** - Windows launcher

---

## 🧪 **Testing/Debugging Files (Consider Removing)**

### **TFL Files (Testing Results)**py
- `tfl_files/balance_patch_original.tfl` - **TESTING** - Generated during troubleshooting
- `tfl_files/balance_patch_fixed.tfl` - **TESTING** - Generated during troubleshooting
- `tfl_files/pokemon_stats_temp.tfl` - **TESTING** - HMA paste result for analysis
- `tfl_files/pokemon_stats_corrected.tfl` - **TESTING** - Generated during troubleshooting
- `tfl_files/test_format1.tfl` - **TESTING** - Various test formats
- `tfl_files/test_format2.tfl` - **TESTING** - Various test formats
- `tfl_files/test_format3.tfl` - **TESTING** - Various test formats

### **Diagnostic Scripts (Testing Tools)**
- `python_scripts/validate_tfl.py` - **TESTING** - Validates TFL files
- `python_scripts/diagnose_tfl.py` - **TESTING** - Diagnoses TFL parsing issues
- `python_scripts/detailed_comparison.py` - **TESTING** - Compares different TFL formats
- `python_scripts/analyze_working_format.py` - **TESTING** - Analyzes working HMA formats

### **TFL Generation Scripts (Alternative Approaches)**
- `python_scripts/generate_from_original.py` - **ALTERNATIVE** - Generates TFL from original data
- `python_scripts/generate_from_template.py` - **ALTERNATIVE** - Generates TFL from template
- `python_scripts/json_to_hma_dynamic.py` - **ALTERNATIVE** - Generates TFL from JSON (has syntax issues)

### **Report Files (Testing Output)**
- `txt_files/validation_report.txt` - **TESTING** - Validation results
- `txt_files/detailed_comparison_report.txt` - **TESTING** - Comparison results

---

## 🗑️ **Recommended Cleanup Actions**

### **Phase 1: Remove Testing Files**
```bash
# Remove test TFL files
rm tfl_files/test_format*.tfl
rm tfl_files/balance_patch_*.tfl
rm tfl_files/pokemon_stats_*.tfl

# Remove diagnostic scripts
rm python_scripts/validate_tfl.py
rm python_scripts/diagnose_tfl.py
rm python_scripts/detailed_comparison.py
rm python_scripts/analyze_working_format.py
rm python_scripts/generate_from_*.py

# Remove report files
rm txt_files/validation_report.txt
rm txt_files/detailed_comparison_report.txt
```

### **Phase 2: Keep Essential Structure**
```
pokeeditor/
├── python_scripts/
│   ├── generate_cache.py          # ✅ Keep
│   ├── export_to_excel.py         # ✅ Keep
│   ├── generate_hma_format.py     # ✅ Keep (RECOMMENDED)
│   └── run_script.py              # ✅ Keep
├── json_files/
│   ├── custom_pokemon.json        # ✅ Keep
│   └── pokemon_cache.json         # ✅ Keep
├── txt_files/
│   ├── pokemon.stats.txt          # ✅ Keep
│   ├── abilities.names.txt        # ✅ Keep
│   └── hma_pokemon_table.txt      # ✅ Keep (output)
├── excel_files/                   # ✅ Keep
├── web app files                  # ✅ Keep
└── documentation                  # ✅ Keep
```

---

## 🎯 **Simplified Workflow (After Cleanup)**

1. **Edit Data**: Use web app or edit `json_files/custom_pokemon.json` directly
2. **Generate HMA Format**: Run `generate_hma_format.py` (creates `txt_files/hma_pokemon_table.txt`)
3. **Use in HMA**: Apply the generated data to your ROM
4. **Manual Verification**: Copy results from HMA and manually verify/correct if needed

This gives us a clean, focused approach without the clutter of testing files!
