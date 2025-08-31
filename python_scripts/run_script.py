1#!/usr/bin/env python3
"""
Pokémon Rebalancing Tool - Script Runner
Helps navigate the organized directory structure and run scripts easily.
"""

import os
import sys
import subprocess
from pathlib import Path

def print_header():
    print("=" * 60)
    print("🎮 Pokémon Rebalancing Tool - Script Runner")
    print("=" * 60)

def list_scripts():
    """List all available Python scripts with descriptions."""
    scripts = {
        "generate_cache.py": "Generate Pokémon cache from PokéAPI",
        "export_to_excel.py": "Export data to Excel format",
        "generate_hma_format.py": "Generate HMA internal table format (RECOMMENDED)",
        "generate_hma_reference.py": "Generate HMA reference document for manual editing",
        "create_hma_comparison.py": "Create comparison template for HMA data verification",
        "extract_rom_data.py": "Extract Pokémon data from ROM patches (RECOVERY)",
        "validate_rom_data.py": "Validate ROM data against custom data"
    }
    
    print("\n📁 Available Scripts:")
    print("-" * 40)
    for i, (script, desc) in enumerate(scripts.items(), 1):
        status = "⭐" if "RECOMMENDED" in desc else "  "
        print(f"{i:2d}. {status} {script}")
        print(f"    {desc}")
        print()

def run_script(script_name):
    """Run a specific script."""
    script_path = Path(__file__).parent / script_name
    
    if not script_path.exists():
        print(f"❌ Error: Script '{script_name}' not found!")
        return False
    
    print(f"🚀 Running {script_name}...")
    print("-" * 40)
    
    try:
        # Change to the parent directory (project root) so scripts can find their files
        os.chdir(Path(__file__).parent.parent)
        
        # Run the script
        result = subprocess.run([sys.executable, str(script_path)], 
                              capture_output=False, text=True)
        
        if result.returncode == 0:
            print(f"\n✅ {script_name} completed successfully!")
        else:
            print(f"\n❌ {script_name} failed with exit code {result.returncode}")
        
        return result.returncode == 0
        
    except Exception as e:
        print(f"❌ Error running {script_name}: {e}")
        return False

def show_directory_info():
    """Show information about the organized directory structure."""
    print("\n📂 Directory Structure:")
    print("-" * 40)
    directories = {
        "python_scripts/": "All Python scripts for data processing",
        "json_files/": "JSON data files (custom_pokemon.json, cache, etc.)",
        "tfl_files/": "Table Format Language files (for reference/debugging)",
        "txt_files/": "Text files including HMA table format (correct format)",
        "excel_files/": "Excel spreadsheet files",
        "mds/": "Markdown documentation and reference files"
    }
    
    for dir_name, description in directories.items():
        print(f"📁 {dir_name}")
        print(f"   {description}")
        print()

def main():
    print_header()
    
    while True:
        print("\n🔧 What would you like to do?")
        print("1. List available scripts")
        print("2. Run a script")
        print("3. Show directory structure")
        print("4. Quick start (generate HMA format)")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            list_scripts()
            
        elif choice == "2":
            list_scripts()
            script_name = input("\nEnter script name to run: ").strip()
            if script_name:
                run_script(script_name)
            else:
                print("❌ No script name provided.")
                
        elif choice == "3":
            show_directory_info()
            
        elif choice == "4":
            print("\n🚀 Quick Start - Generating HMA Format...")
            print("This is the recommended approach for HMA compatibility.")
            success = run_script("generate_hma_format.py")
            if success:
                print("\n📋 Next Steps:")
                print("1. Check txt_files/hma_pokemon_table.txt")
                print("2. Use this file in Hex Maniac Advance")
                print("3. Open your ROM in HMA")
                print("4. Navigate to Pokemon Stats table")
                print("5. Use HMA's table editor or scripting system")
                
        elif choice == "5":
            print("\n👋 Goodbye!")
            break
            
        else:
            print("❌ Invalid choice. Please enter 1-5.")

if __name__ == "__main__":
    main()
