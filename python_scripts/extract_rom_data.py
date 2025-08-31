#!/usr/bin/env python3
"""
ROM Data Extraction Script

This script helps extract Pokémon data from ROM patches and format it for our custom_pokemon.json.
It's designed to help recreate missing data files from existing ROM patches.
"""

import json
import os
import re
from datetime import datetime

def extract_pokemon_data(rom_text):
    """
    Extract Pokémon data from ROM patch text.
    This is a flexible extractor that can handle various formats.
    """
    pokemon_data = {}
    
    # Split into lines
    lines = rom_text.strip().split('\n')
    
    for line in lines:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        
        # Skip TFL header lines (they start with @! and contain table structure)
        if line.startswith('@!') and 'data.pokemon.stats' in line:
            print(f"⏭️  Skipping TFL header: {line[:50]}...")
            continue
            
        # Skip lines that are clearly not Pokémon data
        if 'data.pokemon.stats' in line and not any(char.isdigit() for char in line):
            print(f"⏭️  Skipping table structure line: {line[:50]}...")
            continue
            
        # Try different parsing strategies
        pokemon = parse_pokemon_line(line)
        if pokemon:
            pokemon_data[pokemon['name']] = pokemon
    
    return pokemon_data

def parse_pokemon_line(line):
    """
    Parse a line containing Pokémon data.
    This is a flexible parser that can handle multiple formats.
    """
    # Strategy 1: Look for HMA format [stats...]
    if line.startswith('[') and line.endswith(']'):
        return parse_hma_format(line)
    
    # Strategy 2: Look for comma-separated values
    elif ',' in line:
        return parse_csv_format(line)
    
    # Strategy 3: Look for tab-separated values
    elif '\t' in line:
        return parse_tsv_format(line)
    
    # Strategy 4: Look for space-separated values with Pokémon names
    else:
        return parse_space_separated(line)
    
    return None

def parse_hma_format(line):
    """Parse HMA internal format: [hp. attack. def. speed. spatk. spdef. ...]"""
    try:
        # Remove brackets
        content = line[1:-1]
        
        # Split by periods and spaces
        parts = re.split(r'\.\s*', content)
        
        if len(parts) < 6:
            return None
            
        # Extract stats
        pokemon = {
            'name': 'Unknown',  # We'll need to extract this from context
            'hp': int(parts[0]) if parts[0].isdigit() else 0,
            'attack': int(parts[1]) if parts[1].isdigit() else 0,
            'defense': int(parts[2]) if parts[2].isdigit() else 0,
            'speed': int(parts[3]) if parts[3].isdigit() else 0,
            'sp_attack': int(parts[4]) if parts[4].isdigit() else 0,
            'sp_defense': int(parts[5]) if parts[5].isdigit() else 0,
        }
        
        # Try to extract more data
        if len(parts) > 6:
            # Look for types
            for part in parts[6:]:
                if 'data.pokemon.type.names' in part:
                    if 'type1' not in pokemon:
                        pokemon['type1'] = part.replace('.data.pokemon.type.names', '')
                    elif 'type2' not in pokemon:
                        pokemon['type2'] = part.replace('.data.pokemon.type.names', '')
        
        return pokemon
        
    except Exception as e:
        print(f"Error parsing HMA format: {e}")
        return None

def parse_csv_format(line):
    """Parse comma-separated format."""
    try:
        parts = [part.strip() for part in line.split(',')]
        
        # Look for patterns like: Name, HP, Attack, Defense, Speed, SpAtk, SpDef, Type1, Type2
        if len(parts) >= 7:
            pokemon = {
                'name': parts[0],
                'hp': int(parts[1]) if parts[1].isdigit() else 0,
                'attack': int(parts[2]) if parts[2].isdigit() else 0,
                'defense': int(parts[3]) if parts[3].isdigit() else 0,
                'speed': int(parts[4]) if parts[4].isdigit() else 0,
                'sp_attack': int(parts[5]) if parts[5].isdigit() else 0,
                'sp_defense': int(parts[6]) if parts[6].isdigit() else 0,
            }
            
            # Add types if available
            if len(parts) > 7:
                pokemon['type1'] = parts[7]
            if len(parts) > 8:
                pokemon['type2'] = parts[8] if parts[8] != 'null' else None
                
            return pokemon
            
    except Exception as e:
        print(f"Error parsing CSV format: {e}")
        return None
    
    return None

def parse_tsv_format(line):
    """Parse tab-separated format."""
    try:
        parts = [part.strip() for part in line.split('\t')]
        
        # Similar to CSV but with tabs
        if len(parts) >= 7:
            pokemon = {
                'name': parts[0],
                'hp': int(parts[1]) if parts[1].isdigit() else 0,
                'attack': int(parts[2]) if parts[2].isdigit() else 0,
                'defense': int(parts[3]) if parts[3].isdigit() else 0,
                'speed': int(parts[4]) if parts[4].isdigit() else 0,
                'sp_attack': int(parts[5]) if parts[5].isdigit() else 0,
                'sp_defense': int(parts[6]) if parts[6].isdigit() else 0,
            }
            
            if len(parts) > 7:
                pokemon['type1'] = parts[7]
            if len(parts) > 8:
                pokemon['type2'] = parts[8] if parts[8] != 'null' else None
                
            return pokemon
            
    except Exception as e:
        print(f"Error parsing TSV format: {e}")
        return None
    
    return None

def parse_space_separated(line):
    """Parse space-separated format."""
    try:
        parts = line.split()
        
        # Look for patterns like: Name HP Attack Defense Speed SpAtk SpDef Type1 Type2
        if len(parts) >= 7:
            # Check if first part looks like a name (not a number)
            if not parts[0].isdigit():
                pokemon = {
                    'name': parts[0],
                    'hp': int(parts[1]) if parts[1].isdigit() else 0,
                    'attack': int(parts[2]) if parts[2].isdigit() else 0,
                    'defense': int(parts[3]) if parts[3].isdigit() else 0,
                    'speed': int(parts[4]) if parts[4].isdigit() else 0,
                    'sp_attack': int(parts[5]) if parts[5].isdigit() else 0,
                    'sp_defense': int(parts[6]) if parts[6].isdigit() else 0,
                }
                
                if len(parts) > 7:
                    pokemon['type1'] = parts[7]
                if len(parts) > 8:
                    pokemon['type2'] = parts[8] if parts[8] != 'null' else None
                    
                return pokemon
                
    except Exception as e:
        print(f"Error parsing space-separated format: {e}")
        return None
    
    return None

def format_for_custom_json(pokemon_data):
    """
    Format extracted data to match our custom_pokemon.json structure.
    This ensures clean, frontend-compatible JSON without HMA-specific formatting.
    """
    formatted_data = {}
    
    for pokemon_name, data in pokemon_data.items():
        # Clean the Pokémon name (remove any HMA formatting)
        clean_name = clean_pokemon_name(pokemon_name)
        
        # Calculate BST
        bst = data.get('hp', 0) + data.get('attack', 0) + data.get('defense', 0) + \
              data.get('speed', 0) + data.get('sp_attack', 0) + data.get('sp_defense', 0)
        
        # Clean type names (remove HMA references)
        type1 = clean_type_name(data.get('type1', 'Normal'))
        type2 = clean_type_name(data.get('type2'))
        
        formatted_data[clean_name] = {
            "Name": clean_name,
            "HP": data.get('hp', 0),
            "Attack": data.get('attack', 0),
            "Defense": data.get('defense', 0),
            "Speed": data.get('speed', 0),
            "Sp Atk": data.get('sp_attack', 0),
            "Sp Def": data.get('sp_defense', 0),
            "Type 1": type1,
            "Type 2": type2,
            "BST": bst
        }
    
    return formatted_data

def clean_pokemon_name(name):
    """Clean Pokémon name by removing HMA formatting and special characters."""
    if not name or name == 'Unknown':
        return 'Unknown'
    
    # Remove HMA-specific formatting
    clean_name = name
    
    # Remove any HMA table references
    if '.data.pokemon.stats' in clean_name:
        clean_name = clean_name.replace('.data.pokemon.stats', '')
    
    # Remove any special characters that might interfere with frontend
    clean_name = clean_name.replace('#', '').replace('+', '').replace('~', '')
    
    # Clean up extra spaces
    clean_name = ' '.join(clean_name.split())
    
    return clean_name

def clean_type_name(type_name):
    """Clean type name by removing HMA formatting."""
    if not type_name:
        return None
    
    # Remove HMA type references
    if '.data.pokemon.type.names' in type_name:
        clean_type = type_name.replace('.data.pokemon.type.names', '')
    else:
        clean_type = type_name
    
    # Clean up any remaining formatting
    clean_type = clean_type.strip()
    
    return clean_type

def save_custom_pokemon(data, filename=None):
    """Save formatted data to custom_pokemon.json."""
    if not filename:
        filename = "json_files/custom_pokemon.json"
    
    # Create backup of existing file if it exists
    if os.path.exists(filename):
        backup_name = f"{filename}.backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        os.rename(filename, backup_name)
        print(f"Backup created: {backup_name}")
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    # Save new data
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"Custom Pokémon data saved: {filename}")
    return filename

def main():
    """Main extraction function."""
    print("ROM Data Extraction Script")
    print("=" * 40)
    print("This script helps extract Pokémon data from ROM patches")
    print("and recreate your missing custom_pokemon.json file.")
    print("\n" + "=" * 40)
    print("INSTRUCTIONS:")
    print("=" * 40)
    print("1. Save your ROM patch data to a text file")
    print("2. Run this script with the filename as an argument")
    print("3. Or run without arguments to use the default 'rom_patch_data.txt'")
    print("\nSupported formats:")
    print("- HMA internal format: [hp. attack. def. speed. spatk. spdef. ...]")
    print("- CSV format: Name, HP, Attack, Defense, Speed, SpAtk, SpDef, Type1, Type2")
    print("- TSV format: Name\tHP\tAttack\tDefense\tSpeed\tSpAtk\tSpDef\tType1\tType2")
    print("- Space-separated: Name HP Attack Defense Speed SpAtk SpDef Type1 Type2")
    print("=" * 40)
    
    # Get input file from command line or use default
    import sys
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    else:
        input_file = "rom_patch_data.txt"
        print(f"\nNo file specified, using default: {input_file}")
        print("To specify a different file, run: python extract_rom_data.py your_file.txt")
    
    # Check if file exists
    if not os.path.exists(input_file):
        print(f"\n❌ Error: File '{input_file}' not found!")
        print("\nPlease either:")
        print(f"1. Create a file named '{input_file}' with your ROM patch data, or")
        print("2. Run with a specific filename: python extract_rom_data.py your_file.txt")
        return
    
    # Read ROM data from file
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            rom_data_text = f.read()
        print(f"\n📁 Reading data from: {input_file}")
        print(f"📊 File size: {len(rom_data_text)} characters")
    except Exception as e:
        print(f"\n❌ Error reading file '{input_file}': {e}")
        return
    
    if not rom_data_text.strip():
        print("❌ File is empty. Please add your ROM patch data.")
        return
    
    # Count lines for user feedback
    line_count = len(rom_data_text.strip().split('\n'))
    print(f"📝 Processing {line_count} lines of ROM data...")
    
    # Extract data
    pokemon_data = extract_pokemon_data(rom_data_text)
    
    if not pokemon_data:
        print("❌ Could not extract any Pokémon data from the provided text.")
        print("Please check the format and try again.")
        return
    
    print(f"✅ Extracted data for {len(pokemon_data)} Pokémon!")
    
    # Show extracted data (limit to first 10 for readability)
    print("\nExtracted Pokémon (showing first 10):")
    for i, (name, data) in enumerate(pokemon_data.items()):
        if i >= 10:
            print(f"  ... and {len(pokemon_data) - 10} more")
            break
        print(f"  {name}: HP={data.get('hp', '?')}, Atk={data.get('attack', '?')}, Def={data.get('defense', '?')}, "
              f"Spd={data.get('speed', '?')}, SpAtk={data.get('sp_attack', '?')}, SpDef={data.get('sp_defense', '?')}")
    
    # Format for custom JSON
    formatted_data = format_for_custom_json(pokemon_data)
    
    # Save to file
    output_file = save_custom_pokemon(formatted_data)
    
    print(f"\n🎉 Success! Your custom_pokemon.json has been recreated with {len(formatted_data)} Pokémon.")
    print(f"File saved: {output_file}")
    print("\nNext steps:")
    print("1. Review the generated file to ensure accuracy")
    print("2. Run generate_hma_format.py to create HMA-compatible data")
    print("3. Use the HMA reference documents for manual editing")

if __name__ == "__main__":
    main()
