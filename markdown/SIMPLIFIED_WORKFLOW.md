# 🎯 Simplified Pokémon Rebalancing Workflow

## ✅ **Cleanup Complete!**

We've successfully removed all the redundant testing files and now have a clean, focused project structure.

---

## 📁 **Current Clean Structure**

```
pokeeditor/
├── python_scripts/
│   ├── generate_cache.py          # ✅ Generate Pokémon data from PokéAPI
│   ├── export_to_excel.py         # ✅ Export to Excel for easy editing
│   ├── generate_hma_format.py     # ✅ Generate HMA table format (RECOMMENDED)
│   └── run_script.py              # ✅ Script runner
├── json_files/
│   ├── custom_pokemon.json        # ✅ Your custom modifications
│   └── pokemon_cache.json         # ✅ Base Pokémon data
├── txt_files/
│   ├── pokemon.stats.txt          # ✅ Original reference data
│   ├── abilities.names.txt        # ✅ Ability names
│   └── hma_pokemon_table.txt      # ✅ HMA-compatible output
├── excel_files/                   # ✅ Excel exports
├── web app files                  # ✅ Web interface
└── documentation                  # ✅ Guides and README
```

---

## 🚀 **Simplified Workflow**

### **Step 1: Edit Your Pokémon Data**
**Option A: Use the Web App**
1. Open `index.html` in your browser
2. Edit Pokémon stats, types, and abilities
3. Download the modified JSON

**Option B: Edit JSON Directly**
1. Edit `json_files/custom_pokemon.json`
2. Add your custom modifications

### **Step 2: Generate HMA-Compatible Data**
```bash
# Option A: Use the script runner
python python_scripts/run_script.py
# Choose option 4 for "Quick start"

# Option B: Run directly
python python_scripts/generate_hma_format.py
```

This creates `txt_files/hma_pokemon_table.txt` in HMA's internal format.

### **Step 3: Use in Hex Maniac Advance**
1. Open your ROM in HMA
2. Navigate to the Pokemon Stats table
3. Use HMA's table editor or scripting system
4. Apply your modifications

### **Step 4: Manual Verification (Your Plan)**
1. Copy the results from HMA back to a file
2. Create a reference document showing what was applied correctly
3. Manually edit any values that didn't transfer properly
4. Use this as a guide for future modifications

---

## 🎯 **Key Benefits of This Approach**

1. **Clean & Focused**: No more confusing test files
2. **HMA-Compatible**: Uses HMA's actual internal format
3. **Manual Verification**: You can verify and correct results
4. **Repeatable**: Clear workflow for future modifications
5. **Organized**: Everything in logical directories

---

## 🔧 **Testing Each Script**

As per your plan, let's test each essential script one by one:

### **Test 1: generate_cache.py**
- **Purpose**: Fetches Pokémon data from PokéAPI
- **Test**: Run it to ensure it can fetch and cache data
- **Output**: Creates `json_files/pokemon_cache.json`

### **Test 2: export_to_excel.py**
- **Purpose**: Exports data to Excel for easy editing
- **Test**: Run it to create an Excel file from your JSON
- **Output**: Creates `excel_files/custom_pokedex.xlsx`

### **Test 3: generate_hma_format.py**
- **Purpose**: Creates HMA-compatible table format
- **Test**: Run it to generate the HMA table data
- **Output**: Creates `txt_files/hma_pokemon_table.txt`

---

## 📝 **Next Steps**

1. **Test each script individually** (as you planned)
2. **Create test output files** for verification
3. **Document any issues** found during testing
4. **Refine the workflow** based on test results

This gives us a much cleaner, more manageable project! 🎉
