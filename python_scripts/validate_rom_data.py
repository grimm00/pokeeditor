#!/usr/bin/env python3
"""
ROM Data Validation Script

This script helps validate data extracted from ROM patches and compares it with our expected values.
It can be used to:
1. Validate data pasted from HMA
2. Compare ROM data with our custom_pokemon.json
3. Identify discrepancies and data corruption
4. Help recreate missing custom_pokemon.json data
"""

import json
import os
import re
from datetime import datetime

def load_custom_pokemon():
    """Load custom Pokémon data from JSON file."""
    try:
        with open("json_files/custom_pokemon.json", 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print("Warning: custom_pokemon.json not found.")
        return {}

def load_hma_format():
    """Load the HMA format data we generated."""
    try:
        with open("txt_files/hma_pokemon_table.txt", 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print("Warning: hma_pokemon_table.txt not found.")
        return ""

def parse_rom_data(rom_data_text):
    """
    Parse ROM data text (pasted from HMA or extracted from patch).
    This is a flexible parser that can handle various formats.
    """
    pokemon_entries = {}
    
    # Split into lines and process each one
    lines = rom_data_text.strip().split('\n')
    
    for line in lines:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
            
        # Try to extract Pokémon data
        # This is a flexible parser - we'll need to adjust based on your actual format
        try:
            # Look for patterns like [stats...] or other HMA formats
            if line.startswith('[') and line.endswith(']'):
                # Extract data from HMA format
                data = parse_hma_line(line)
                if data:
                    pokemon_entries[data.get('name', 'Unknown')] = data
            else:
                # Try to parse other formats
                data = parse_alternative_line(line)
                if data:
                    pokemon_entries[data.get('name', 'Unknown')] = data
                    
        except Exception as e:
            print(f"Warning: Could not parse line: {line[:50]}... Error: {e}")
            continue
    
    return pokemon_entries

def parse_hma_line(line):
    """Parse a line in HMA format: [hp. attack. def. speed. spatk. spdef. type1 type2 ...]"""
    try:
        # Remove brackets
        content = line[1:-1]
        
        # Split by periods and spaces
        parts = re.split(r'\.\s*', content)
        
        if len(parts) < 6:
            return None
            
        # Extract basic stats
        data = {
            'hp': int(parts[0]) if parts[0].isdigit() else 0,
            'attack': int(parts[1]) if parts[1].isdigit() else 0,
            'defense': int(parts[2]) if parts[2].isdigit() else 0,
            'speed': int(parts[3]) if parts[3].isdigit() else 0,
            'sp_attack': int(parts[4]) if parts[4].isdigit() else 0,
            'sp_defense': int(parts[5]) if parts[5].isdigit() else 0,
        }
        
        # Try to extract more data if available
        if len(parts) > 6:
            # Look for type information
            for part in parts[6:]:
                if 'data.pokemon.type.names' in part:
                    if 'type1' not in data:
                        data['type1'] = part.replace('.data.pokemon.type.names', '')
                    elif 'type2' not in data:
                        data['type2'] = part.replace('.data.pokemon.type.names', '')
                        
        return data
        
    except Exception as e:
        print(f"Error parsing HMA line: {e}")
        return None

def parse_alternative_line(line):
    """Parse alternative line formats."""
    # This is a placeholder - we'll customize this based on your actual ROM patch format
    return None

def validate_data(rom_data, custom_data):
    """Compare ROM data with our custom data and identify discrepancies."""
    validation_report = {
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'total_pokemon': len(rom_data),
        'discrepancies': [],
        'missing_in_rom': [],
        'missing_in_custom': [],
        'summary': {}
    }
    
    # Check each Pokémon in ROM data
    for pokemon_name, rom_stats in rom_data.items():
        if pokemon_name in custom_data:
            # Compare stats
            custom_stats = custom_data[pokemon_name]
            discrepancies = compare_pokemon_stats(pokemon_name, rom_stats, custom_stats)
            if discrepancies:
                validation_report['discrepancies'].extend(discrepancies)
        else:
            validation_report['missing_in_custom'].append(pokemon_name)
    
    # Check for Pokémon in custom data but not in ROM
    for pokemon_name in custom_data:
        if pokemon_name not in rom_data:
            validation_report['missing_in_rom'].append(pokemon_name)
    
    # Generate summary
    validation_report['summary'] = {
        'total_discrepancies': len(validation_report['discrepancies']),
        'pokemon_with_issues': len(set(d['pokemon'] for d in validation_report['discrepancies'])),
        'data_quality': 'Good' if len(validation_report['discrepancies']) == 0 else 'Issues Found'
    }
    
    return validation_report

def compare_pokemon_stats(pokemon_name, rom_stats, custom_stats):
    """Compare stats between ROM data and custom data."""
    discrepancies = []
    
    # Compare base stats
    stat_fields = ['hp', 'attack', 'defense', 'speed', 'sp_attack', 'sp_defense']
    
    for field in stat_fields:
        rom_value = rom_stats.get(field, 0)
        custom_value = custom_stats.get(field, 0)
        
        if rom_value != custom_value:
            discrepancies.append({
                'pokemon': pokemon_name,
                'field': field,
                'rom_value': rom_value,
                'custom_value': custom_value,
                'difference': rom_value - custom_value
            })
    
    return discrepancies

def save_validation_report(report, filename=None):
    """Save validation report to file."""
    if not filename:
        filename = f"txt_files/rom_validation_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("ROM Data Validation Report\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"Generated: {report['timestamp']}\n")
        f.write(f"Total Pokémon in ROM: {report['total_pokemon']}\n")
        f.write(f"Data Quality: {report['summary']['data_quality']}\n\n")
        
        if report['discrepancies']:
            f.write("DISCREPANCIES FOUND:\n")
            f.write("-" * 30 + "\n")
            for disc in report['discrepancies']:
                f.write(f"{disc['pokemon']} - {disc['field']}: ROM={disc['rom_value']}, Custom={disc['custom_value']} (diff: {disc['difference']:+d})\n")
            f.write("\n")
        
        if report['missing_in_rom']:
            f.write("POKÉMON MISSING IN ROM:\n")
            f.write("-" * 30 + "\n")
            for pokemon in report['missing_in_rom']:
                f.write(f"- {pokemon}\n")
            f.write("\n")
        
        if report['missing_in_custom']:
            f.write("POKÉMON IN ROM BUT NOT IN CUSTOM DATA:\n")
            f.write("-" * 30 + "\n")
            for pokemon in report['missing_in_custom']:
                f.write(f"- {pokemon}\n")
            f.write("\n")
    
    print(f"Validation report saved: {filename}")
    return filename

def main():
    """Main validation function."""
    print("ROM Data Validation Script")
    print("=" * 40)
    
    # Load existing data
    custom_data = load_custom_pokemon()
    hma_data = load_hma_format()
    
    print(f"Loaded {len(custom_data)} custom Pokémon entries")
    print(f"HMA format data: {len(hma_data)} characters")
    
    print("\n" + "=" * 40)
    print("INSTRUCTIONS FOR ROM DATA INPUT:")
    print("=" * 40)
    print("1. Copy data FROM your ROM patch or HMA")
    print("2. Paste it below when prompted")
    print("3. Press Enter twice to finish input")
    print("4. The script will validate and compare the data")
    print("\nSupported formats:")
    print("- HMA internal format: [hp. attack. def. speed. spatk. spdef. ...]")
    print("- Other formats (we'll adapt the parser as needed)")
    print("=" * 40)
    
    # Get ROM data from user
    print("\nPaste your ROM data below (press Enter twice when done):")
    rom_lines = []
    while True:
        line = input()
        if line == "" and rom_lines and rom_lines[-1] == "":
            break
        rom_lines.append(line)
    
    rom_data_text = "\n".join(rom_lines[:-1])  # Remove the last empty line
    
    if not rom_data_text.strip():
        print("No data provided. Exiting.")
        return
    
    print(f"\nProcessing {len(rom_lines)} lines of ROM data...")
    
    # Parse and validate
    rom_data = parse_rom_data(rom_data_text)
    print(f"Extracted data for {len(rom_data)} Pokémon")
    
    if rom_data:
        # Validate against custom data
        validation_report = validate_data(rom_data, custom_data)
        
        # Save report
        report_file = save_validation_report(validation_report)
        
        # Display summary
        print(f"\nValidation Complete!")
        print(f"Total Pokémon: {validation_report['total_pokemon']}")
        print(f"Discrepancies: {validation_report['summary']['total_discrepancies']}")
        print(f"Data Quality: {validation_report['summary']['data_quality']}")
        
        if validation_report['discrepancies']:
            print(f"\nIssues found! Check the report: {report_file}")
        else:
            print("\n✅ No discrepancies found!")
            
    else:
        print("❌ Could not extract any Pokémon data from the provided text.")
        print("Please check the format and try again.")

if __name__ == "__main__":
    main()
