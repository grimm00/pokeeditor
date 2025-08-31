#!/usr/bin/env python3
"""
Fix Spacing Issues Script

This script fixes spacing issues in pokemon.stats.txt by replacing all ", ," patterns
with ", " "," (quoted space between commas, with comma after).

This approach preserves the original table format perfectly and works seamlessly with HMA.
"""

import os
import shutil
from datetime import datetime

def fix_spacing_issues(input_file, output_file):
    """Fix spacing issues by replacing ", ," with ", " ","."""
    print(f"Fixing spacing issues: {output_file}")
    print("  Strategy: Replace ', ,' with ', \" \",' (quoted space between commas, with comma after)")
    
    try:
        with open(input_file, 'r', encoding='utf-8') as infile:
            with open(output_file, 'w', encoding='utf-8') as outfile:
                for line_num, line in enumerate(infile, 1):
                    # Replace ", ," with ", " "," (quoted space between commas, with comma after)
                    fixed_line = line.replace(', ,', ', " ",')
                    outfile.write(fixed_line)
        
        print(f"  ✅ Created {output_file}")
        return True
    except Exception as e:
        print(f"  ❌ Error creating {output_file}: {e}")
        return False

def count_fixes(input_file):
    """Count how many ", ," patterns exist in the file."""
    count = 0
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            for line in f:
                count += line.count(', ,')
        return count
    except Exception as e:
        print(f"Error counting fixes: {e}")
        return 0

def show_sample_changes(input_file, output_file):
    """Show sample changes from the fix."""
    print(f"\n📝 SAMPLE CHANGES:")
    
    # Find first few lines with ", ,"
    sample_lines = []
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                if ', ,' in line:
                    # Find Pokémon name
                    pokemon_name = "Unknown"
                    if line.startswith('+#') and '#' in line:
                        try:
                            name_start = line.find('+#') + 2
                            name_end = line.find('#,', name_start)
                            if name_end != -1:
                                pokemon_name = line[name_start:name_end]
                        except:
                            pass
                    
                    sample_lines.append({
                        'line_num': line_num,
                        'pokemon_name': pokemon_name,
                        'original': line.strip()
                    })
                    
                    if len(sample_lines) >= 3:  # Show first 3
                        break
    except Exception as e:
        print(f"Error reading sample lines: {e}")
        return
    
    # Show the changes
    for i, sample in enumerate(sample_lines, 1):
        print(f"\n  Example {i}: {sample['pokemon_name']} (Line {sample['line_num']})")
        print(f"    Original: {sample['original']}")
        
        # Show the fix
        fixed_line = sample['original'].replace(', ,', ', " ",')
        print(f"    Fixed:    {fixed_line}")

def main():
    """Main function to fix spacing issues."""
    print("Fix Spacing Issues Script")
    print("=" * 40)
    print("This script fixes spacing issues in pokemon.stats.txt")
    print("by replacing ', ,' patterns with quoted spaces.")
    
    # File paths
    input_file = "txt_files/pokemon.stats.txt"
    output_file = "txt_files/pokemon.stats.fixed.txt"
    
    # Check if input file exists
    if not os.path.exists(input_file):
        print(f"❌ Error: {input_file} not found!")
        return
    
    # Count how many fixes will be made
    fix_count = count_fixes(input_file)
    print(f"\n📊 Found {fix_count} ', ,' patterns to fix")
    
    if fix_count == 0:
        print("✅ No spacing issues found - no fixes needed!")
        return
    
    # Create backup of original
    backup_file = f"txt_files/pokemon.stats.backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    try:
        shutil.copy2(input_file, backup_file)
        print(f"📁 Created backup: {backup_file}")
    except Exception as e:
        print(f"⚠️  Warning: Could not create backup: {e}")
    
    # Fix spacing issues
    success = fix_spacing_issues(input_file, output_file)
    
    # Show sample changes
    if success:
        show_sample_changes(input_file, output_file)
    
    print(f"\n💡 SUMMARY:")
    print(f"- Original file: {input_file}")
    print(f"- Fixed file: {output_file}")
    print(f"- Total fixes applied: {fix_count}")
    
    print(f"\n🎯 NEXT STEPS:")
    print(f"1. Review the fixed file to ensure it looks correct")
    print(f"2. Test the fixed file with HMA to verify it works")
    print(f"3. Replace the original file with the fixed version if satisfied")
    
    print(f"\n⚠️  IMPORTANT:")
    print(f"- This creates a FIXED version - your original file is unchanged")
    print(f"- Test thoroughly before replacing the original")
    print(f"- The original file is backed up as: {backup_file}")

if __name__ == "__main__":
    main()
