#!/usr/bin/env python3
"""
Generate Balance Patch Script

This script generates a balance patch by applying custom Pokémon changes from custom_pokemon.json
to the base pokemon.stats.tfl, while automatically fixing spacing issues.

The script:
1. Loads custom Pokémon data from custom_pokemon.json
2. Reads the base pokemon.stats.tfl file
3. Applies custom changes to the base data
4. Automatically fixes spacing issues (", ," → ", " ",")
5. Generates a clean balance patch with proper formatting
"""

import json
import os
import re
from datetime import datetime

def load_ability_mapping():
    """Load the ability name to number mapping from abilities.names.txt."""
    ability_map = {}
    
    try:
        with open('abilities.names.txt', 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        for i, line in enumerate(lines):
            if line.startswith('+"') and line.endswith('"\n'):
                # Extract ability name (remove +" and ")
                ability_name = line[2:-2]
                # Map ability name to number (0-based)
                ability_map[ability_name] = i
        
        print(f"📚 Loaded {len(ability_map)} ability mappings")
        return ability_map
        
    except FileNotFoundError:
        print(f"❌ Error: abilities.names.txt not found!")
        return {}
    except Exception as e:
        print(f"❌ Error loading abilities: {e}")
        return {}

def get_truncated_type_name(full_type_name):
    """Convert full type names to truncated versions used in TFL files."""
    type_mapping = {
        "Psychic": "Psychc",
        "Electric": "Electr", 
        "Fighting": "Fight",
        "Grass": "Grass",
        "Fire": "Fire",
        "Water": "Water",
        "Ice": "Ice",
        "Rock": "Rock",
        "Ground": "Ground",
        "Flying": "Flying",
        "Normal": "Normal",
        "Poison": "Poison",
        "Bug": "Bug",
        "Ghost": "Ghost",
        "Steel": "Steel",
        "Dark": "Dark",
        "Fairy": "Fairy",
        "Dragon": "Dragon"
    }
    return type_mapping.get(full_type_name, full_type_name)

def load_custom_pokemon():
    """Load custom Pokémon data from JSON file."""
    try:
        with open('json_files/custom_pokemon.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ Error loading custom_pokemon.json: {e}")
        return {}

def load_base_stats():
    """Load base Pokémon stats from TFL file."""
    try:
        with open('tfl_files/pokemon.stats.tfl', 'r', encoding='utf-8') as f:
            return f.readlines()
    except Exception as e:
        print(f"❌ Error loading pokemon.stats.tfl: {e}")
        return []

def find_pokemon_line(pokemon_name, base_lines):
    """Find the line containing a specific Pokémon in the base stats."""
    # Clean up the name for searching (remove special characters)
    clean_name = pokemon_name.replace("'", "").replace("-", "")
    
    for i, line in enumerate(base_lines):
        if line.startswith('+#') and clean_name.lower() in line.lower():
            return i, line
    return None, None

def parse_pokemon_line(line):
    """Parse a Pokémon line into its components."""
    if not line or not line.startswith('+#'):
        return None
    
    # Split by commas and clean up
    parts = [part.strip() for part in line.split(',')]
    
    # Extract Pokémon name
    name_match = re.search(r'#([^#]+)#', line)
    if not name_match:
        return None
    
    pokemon_name = name_match.group(1)
    
    # Parse the stats (assuming standard format)
    try:
        # Skip the name part and parse stats
        stats = {
            'name': pokemon_name,
            'hp': int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 0,
            'attack': int(parts[2]) if len(parts) > 2 and parts[2].isdigit() else 0,
            'defense': int(parts[3]) if len(parts) > 3 and parts[3].isdigit() else 0,
            'speed': int(parts[4]) if len(parts) > 4 and parts[4].isdigit() else 0,
            'sp_atk': int(parts[5]) if len(parts) > 5 and parts[5].isdigit() else 0,
            'sp_def': int(parts[6]) if len(parts) > 6 and parts[6].isdigit() else 0,
            'raw_line': line.strip()
        }
        return stats
    except (ValueError, IndexError) as e:
        print(f"⚠️  Warning: Could not parse line for {pokemon_name}: {e}")
        return None

def apply_custom_changes(base_lines, custom_pokemon, ability_map):
    """Apply custom changes to the base stats."""
    modified_lines = base_lines.copy()
    changes_applied = 0
    
    print(f"\n🔧 Applying custom changes for {len(custom_pokemon)} Pokémon...")
    
    for pokemon_name, custom_data in custom_pokemon.items():
        # Find the Pokémon in the base stats
        line_index, original_line = find_pokemon_line(pokemon_name, base_lines)
        
        if line_index is None:
            print(f"⚠️  Warning: {pokemon_name} not found in base stats")
            continue
        
        # Parse the original line
        original_stats = parse_pokemon_line(original_line)
        if not original_stats:
            print(f"⚠️  Warning: Could not parse {pokemon_name} line")
            continue
        
        # Create the modified line
        modified_line = create_modified_line(original_line, custom_data, ability_map)
        if modified_line:
            modified_lines[line_index] = modified_line
            changes_applied += 1
            print(f"  ✅ Modified {pokemon_name}")
    
    print(f"📊 Applied changes to {changes_applied} Pokémon")
    return modified_lines

def create_modified_line(original_line, custom_data, ability_map):
    """Create a modified line with custom stats, types, and abilities."""
    try:
        # Split the original line by commas, but preserve original spacing
        parts = original_line.split(',')
        
        # Update the stats based on custom data, preserving original spacing
        if 'HP' in custom_data:
            parts[1] = f" {custom_data['HP']}"
        if 'Attack' in custom_data:
            parts[2] = f" {custom_data['Attack']}"
        if 'Defense' in custom_data:
            parts[3] = f" {custom_data['Defense']}"
        if 'Speed' in custom_data:
            parts[4] = f" {custom_data['Speed']}"
        if 'Sp Atk' in custom_data:
            parts[5] = f" {custom_data['Sp Atk']}"
        if 'Sp Def' in custom_data:
            parts[6] = f" {custom_data['Sp Def']}"
        
        # Update types (positions 7 and 8)
        if 'Type 1' in custom_data and custom_data['Type 1'] is not None:
            truncated_type1 = get_truncated_type_name(custom_data['Type 1'])
            parts[7] = f" {truncated_type1}"
        if 'Type 2' in custom_data and custom_data['Type 2'] is not None:
            truncated_type2 = get_truncated_type_name(custom_data['Type 2'])
            parts[8] = f" {truncated_type2}"
        
        # Update abilities (positions 20, 21, and 22)
        if 'Ability 1' in custom_data and custom_data['Ability 1'] is not None and custom_data['Ability 1'] != '0':
            ability_name = custom_data['Ability 1']
            if ability_name in ability_map:
                ability_num = ability_map[ability_name]
                parts[20] = f" {ability_num}"
            else:
                print(f"⚠️  Warning: Unknown ability '{ability_name}' for Ability 1")
        
        if 'Ability 2' in custom_data and custom_data['Ability 2'] is not None and custom_data['Ability 2'] != '0':
            ability_name = custom_data['Ability 2']
            if ability_name in ability_map:
                ability_num = ability_map[ability_name]
                parts[21] = f" {ability_num}"
            else:
                print(f"⚠️  Warning: Unknown ability '{ability_name}' for Ability 2")
        
        if 'Hidden Ability' in custom_data and custom_data['Hidden Ability'] is not None and custom_data['Hidden Ability'] != '0':
            ability_name = custom_data['Hidden Ability']
            if ability_name in ability_map:
                ability_num = ability_map[ability_name]
                parts[22] = f" {ability_num}"
            else:
                print(f"⚠️  Warning: Unknown ability '{ability_name}' for Hidden Ability")
        
        # Reconstruct the line with original spacing preserved
        modified_line = ','.join(parts)
        
        # Apply spacing fix
        modified_line = modified_line.replace(', ,', ', " ",')
        
        return modified_line
        
    except Exception as e:
        print(f"⚠️  Warning: Error modifying line: {e}")
        return None

def fix_spacing_issues(lines):
    """Fix spacing issues by replacing ', ,' with ', " ",'."""
    fixed_lines = []
    fixes_applied = 0
    
    print(f"\n🔧 Fixing spacing issues...")
    
    for line in lines:
        original_line = line
        # Replace ", ," with ", " ","
        fixed_line = line.replace(', ,', ', " ",')
        
        if fixed_line != original_line:
            fixes_applied += 1
        
        fixed_lines.append(fixed_line)
    
    print(f"📊 Applied {fixes_applied} spacing fixes")
    return fixed_lines

def generate_balance_patch(modified_lines):
    """Generate the final balance patch."""
    # Create header
    header = f"# Balance Patch Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    header += "# This patch contains custom Pokémon modifications with automatic spacing fixes\n"
    header += "# Format: Original pokemon.stats.tfl with custom changes applied\n\n"
    
    # Combine header with modified lines
    balance_patch = [header] + modified_lines
    
    return balance_patch

def save_balance_patch(balance_patch, output_file):
    """Save the balance patch to a file."""
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.writelines(balance_patch)
        print(f"💾 Saved balance patch to: {output_file}")
        return True
    except Exception as e:
        print(f"❌ Error saving balance patch: {e}")
        return False

def main():
    """Main function to generate the balance patch."""
    print("Generate Balance Patch Script")
    print("=" * 40)
    print("This script creates a balance patch by applying custom changes")
    print("and automatically fixing spacing issues.")
    
    # Load ability mapping
    ability_map = load_ability_mapping()
    if not ability_map:
        print("❌ No ability mapping found. Exiting.")
        return
    
    # Load custom Pokémon data
    custom_pokemon = load_custom_pokemon()
    if not custom_pokemon:
        print("❌ No custom Pokémon data found. Exiting.")
        return
    
    print(f"📁 Loaded {len(custom_pokemon)} custom Pokémon")
    
    # Load base stats
    base_lines = load_base_stats()
    if not base_lines:
        print("❌ No base stats found. Exiting.")
        return
    
    print(f"📁 Loaded {len(base_lines)} base stat lines")
    
    # Apply custom changes
    modified_lines = apply_custom_changes(base_lines, custom_pokemon, ability_map)
    
    # Fix spacing issues
    fixed_lines = fix_spacing_issues(modified_lines)
    
    # Generate balance patch
    balance_patch = generate_balance_patch(fixed_lines)
    
    # Save the balance patch
    output_file = "tfl_files/balance_patch.tfl"
    success = save_balance_patch(balance_patch, output_file)
    
    if success:
        print(f"\n🎉 SUCCESS: Balance patch generated!")
        print(f"📁 Output file: {output_file}")
        print(f"📊 Total lines: {len(balance_patch)}")
        print(f"🔧 Custom changes: {len(custom_pokemon)}")
        
        print(f"\n💡 NEXT STEPS:")
        print(f"1. Review the generated balance patch")
        print(f"2. Test it with HMA to ensure compatibility")
        print(f"3. Use it as your working balance patch")
        
    else:
        print(f"\n❌ FAILED: Could not generate balance patch")

if __name__ == "__main__":
    main()
