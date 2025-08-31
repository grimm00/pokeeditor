import json
import os

def load_custom_data():
    """
    Loads the custom Pokémon data from JSON.
    """
    print("Loading custom Pokémon data...")
    
    try:
        with open("json_files/custom_pokemon.json", 'r', encoding='utf-8') as f:
            custom_data = json.load(f)
        print(f"Loaded {len(custom_data)} custom Pokémon")
        return custom_data
    except FileNotFoundError:
        print("No custom_pokemon.json found, using default data")
        return {}

def generate_hma_table_data(custom_data):
    """
    Generates data in HMA's internal table format.
    Based on the format found in HMA's .toml files:
    [hp. attack. def. speed. spatk. spdef. type1.data.pokemon.type.names type2.data.pokemon.type.names catchRate. baseExp. evs:|t|hp:|atk:|def:|spd:|spatk:|spdef: item1:data.items.stats item2:data.items.stats genderratio. steps2hatch. basehappiness. growthrate. egg1.egggroups egg2.egggroups ability1.data.abilities.names ability2.data.abilities.names runrate. unknown. padding:]data.pokemon.names
    """
    print("Generating HMA table data...")
    
    # Load the original pokemon.stats.txt to get the base data
    base_data = {}
    try:
        with open("txt_files/pokemon.stats.txt", 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line.startswith('+#'):
                    continue
                
                try:
                    # Extract Pokémon name
                    name_part = line.split('#')[1]
                    species_name = name_part.replace('\\sf', ' F').replace('\\sm', ' M').replace('\\s', ' ')
                    
                    # Handle special cases
                    if "Farfetch'd" in species_name: 
                        species_name = "Farfetchd"
                    elif "Mr. Mime" in species_name:
                        species_name = "Mr. Mime"
                    elif "Mime Jr." in species_name:
                        species_name = "Mime Jr."
                    elif "Type: Null" in species_name:
                        species_name = "Type: Null"
                    elif "Tapu Koko" in species_name:
                        species_name = "Tapu Koko"
                    elif "Tapu Lele" in species_name:
                        species_name = "Tapu Lele"
                    elif "Tapu Bulu" in species_name:
                        species_name = "Tapu Bulu"
                    elif "Tapu Fini" in species_name:
                        species_name = "Tapu Fini"
                    elif "Mr. Rime" in species_name:
                        species_name = "Mr. Rime"
                    elif "Unown B" in species_name:
                        species_name = "Unown B"
                    elif "Unown C" in species_name:
                        species_name = "Unown C"
                    elif "Unown D" in species_name:
                        species_name = "Unown D"
                    elif "Unown E" in species_name:
                        species_name = "Unown E"
                    elif "Unown F" in species_name:
                        species_name = "Unown F"
                    elif "Unown G" in species_name:
                        species_name = "Unown G"
                    elif "Unown H" in species_name:
                        species_name = "Unown H"
                    elif "Unown I" in species_name:
                        species_name = "Unown I"
                    elif "Unown J" in species_name:
                        species_name = "Unown J"
                    elif "Unown K" in species_name:
                        species_name = "Unown K"
                    elif "Unown L" in species_name:
                        species_name = "Unown L"
                    elif "Unown M" in species_name:
                        species_name = "Unown M"
                    elif "Unown N" in species_name:
                        species_name = "Unown N"
                    elif "Unown O" in species_name:
                        species_name = "Unown O"
                    elif "Unown P" in species_name:
                        species_name = "Unown P"
                    elif "Unown Q" in species_name:
                        species_name = "Unown Q"
                    elif "Unown R" in species_name:
                        species_name = "Unown R"
                    elif "Unown S" in species_name:
                        species_name = "Unown S"
                    elif "Unown T" in species_name:
                        species_name = "Unown T"
                    elif "Unown U" in species_name:
                        species_name = "Unown U"
                    elif "Unown V" in species_name:
                        species_name = "Unown V"
                    elif "Unown W" in species_name:
                        species_name = "Unown W"
                    elif "Unown X" in species_name:
                        species_name = "Unown X"
                    elif "Unown Y" in species_name:
                        species_name = "Unown Y"
                    elif "Unown Z" in species_name:
                        species_name = "Unown Z"
                    elif "Unown !" in species_name:
                        species_name = "Unown !"
                    elif "Unown ?" in species_name:
                        species_name = "Unown ?"
                    elif "Bad Egg" in species_name:
                        species_name = "Bad Egg"
                    elif "Warrior" in species_name:
                        species_name = "Warrior"
                    
                    base_data[species_name] = line
                    
                except Exception as e:
                    print(f"Error parsing line: {line[:50]}... - {e}")
                    continue
                    
    except FileNotFoundError:
        print(f"Error: Could not find pokemon.stats.txt")
        return None
    
    print(f"Loaded {len(base_data)} base Pokémon")
    
    # Generate HMA table data
    output_lines = []
    modified_count = 0
    
    # Add HMA table header
    output_lines.append("# HMA Pokemon Stats Table Data")
    output_lines.append("# Format: [hp. attack. def. speed. spatk. spdef. type1 type2 catchRate. baseExp. evs item1 item2 genderratio steps2hatch basehappiness growthrate egg1 egg2 ability1 ability2 runrate unknown padding]")
    output_lines.append("")
    
    # Process each Pokémon
    for species_name, base_line in sorted(base_data.items()):
        # Parse the base line to extract current values
        parts = base_line.split(', ')
        
        # Extract current values (assuming standard order)
        current_hp = parts[1] if len(parts) > 1 else "0"
        current_attack = parts[2] if len(parts) > 2 else "0"
        current_defense = parts[3] if len(parts) > 3 else "0"
        current_speed = parts[4] if len(parts) > 4 else "0"
        current_sp_attack = parts[5] if len(parts) > 5 else "0"
        current_sp_defense = parts[6] if len(parts) > 6 else "0"
        current_type1 = parts[7] if len(parts) > 7 else "Normal"
        current_type2 = parts[8] if len(parts) > 8 else "Normal"
        
        # Check if we have custom data for this Pokémon
        if species_name in custom_data:
            custom = custom_data[species_name]
            modified_count += 1
            
            # Apply custom modifications (handle both field name formats)
            if 'HP' in custom:
                current_hp = str(custom['HP'])
            elif 'hp' in custom:
                current_hp = str(custom['hp'])
                
            if 'Attack' in custom:
                current_attack = str(custom['Attack'])
            elif 'attack' in custom:
                current_attack = str(custom['attack'])
                
            if 'Defense' in custom:
                current_defense = str(custom['Defense'])
            elif 'defense' in custom:
                current_defense = str(custom['defense'])
                
            if 'Speed' in custom:
                current_speed = str(custom['Speed'])
            elif 'speed' in custom:
                current_speed = str(custom['speed'])
                
            if 'Sp Atk' in custom:
                current_sp_attack = str(custom['Sp Atk'])
            elif 'sp_attack' in custom:
                current_sp_attack = str(custom['sp_attack'])
                
            if 'Sp Def' in custom:
                current_sp_defense = str(custom['Sp Def'])
            elif 'sp_defense' in custom:
                current_sp_defense = str(custom['sp_defense'])
            
            # Handle types (check both field name formats)
            if 'Type 1' in custom:
                current_type1 = custom['Type 1']
            elif 'type1' in custom:
                current_type1 = custom['type1']
                
            if 'Type 2' in custom:
                current_type2 = custom['Type 2']
            elif 'type2' in custom:
                current_type2 = custom['type2']
            
            print(f"Modified: {species_name}")
        
        # Generate HMA table row
        # Format: [hp. attack. def. speed. spatk. spdef. type1 type2 catchRate. baseExp. evs item1 item2 genderratio steps2hatch basehappiness growthrate egg1 egg2 ability1 ability2 runrate unknown padding]
        hma_row = f"[{current_hp}. {current_attack}. {current_defense}. {current_speed}. {current_sp_attack}. {current_sp_defense}. {current_type1}.data.pokemon.type.names {current_type2}.data.pokemon.type.names catchRate. baseExp. evs:|t|hp:|atk:|def:|spd:|spatk:|spdef: item1:data.items.stats item2:data.items.stats genderratio. steps2hatch. basehappiness. growthrate. egg1.egggroups egg2.egggroups ability1.data.abilities.names ability2.data.abilities.names runrate. unknown. padding:]"
        
        output_lines.append(f"# {species_name}")
        output_lines.append(hma_row)
        output_lines.append("")
    
    print(f"Generated HMA table data with {modified_count} modified Pokémon")
    return output_lines

def main():
    """
    Main function to generate HMA table data.
    """
    print("=== HMA Table Data Generation ===\n")
    
    # Load custom data
    custom_data = load_custom_data()
    
    # Generate HMA table data
    output_lines = generate_hma_table_data(custom_data)
    
    if not output_lines:
        print("Error: Could not generate HMA table data!")
        return
    
    # Write to file
    output_file = "txt_files/hma_pokemon_table.txt"
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(output_lines))
        print(f"\n✅ Generated: {output_file}")
        print(f"\nIMPORTANT DISCOVERY:")
        print(f"HMA doesn't use TFL format! It uses its own internal table format.")
        print(f"The paste issues were because HMA was trying to parse TFL as its internal format.")
        print(f"\nTo use this data in HMA:")
        print(f"1. Open your ROM in HMA")
        print(f"2. Navigate to the Pokemon Stats table")
        print(f"3. Use HMA's table editor to modify the values")
        print(f"4. Or use HMA's scripting system to apply the changes")
        print(f"\nThe TFL approach was incorrect - HMA expects ROM data, not TFL imports.")
    except Exception as e:
        print(f"Error writing file: {e}")

if __name__ == "__main__":
    main()

