# 📊 Pokémon Data Structure Reference Guide

## **🎯 Purpose**
This guide explains the structure of Pokémon data files, what each column means, expected value ranges, and how to identify discrepancies when comparing data from different sources.

**⚠️ IMPORTANT: This guide is designed for ROM hacking projects where you may modify Pokémon types and abilities.**

---

## **📋 Data File Structure**

### **File**: `txt_files/pokemon.stats.txt`
- **Format**: TFL (Table Format Language) with comma-separated values
- **Total Pokémon**: 1290 entries
- **Header**: Contains column definitions and data types

---

## **🔍 Column Breakdown & Expected Values**

### **Column 1: Pokémon Name**
- **Format**: `#PokemonName#`
- **Examples**: `#Bulbasaur#`, `#Charmander#`, `#Squirtle#`
- **Expected**: Valid Pokémon names, no special characters except `#` delimiters
- **Discrepancy Check**: Look for missing `#` symbols, truncated names, or invalid characters

### **Columns 2-7: Base Stats**
- **Column 2**: HP (Hit Points)
- **Column 3**: Attack
- **Column 4**: Defense  
- **Column 5**: Speed
- **Column 6**: Special Attack (Sp. Atk)
- **Column 7**: Special Defense (Sp. Def)

#### **Expected Value Ranges:**
- **HP**: 1-255 (typically 20-255 for regular Pokémon)
- **Attack**: 5-255 (typically 10-255)
- **Defense**: 5-255 (typically 10-255)
- **Speed**: 5-255 (typically 10-255)
- **Sp. Atk**: 10-255 (typically 20-255)
- **Sp. Def**: 10-255 (typically 20-255)

#### **Discrepancy Checks:**
- **Impossible Values**: Any stat below 1 or above 255
- **Unrealistic Values**: Stats that are too low for evolved forms
- **Missing Values**: Empty fields or `null` values
- **Decimal Values**: Stats should be whole numbers only

### **Columns 8-9: Types**
- **Column 8**: Primary Type
- **Column 9**: Secondary Type (can be same as primary or `null`)

#### **Valid Types:**
- Normal, Fire, Water, Electric, Grass, Ice, Fighting, Poison, Ground, Flying, Psychic, Bug, Rock, Ghost, Dragon, Dark, Steel, Fairy

#### **Discrepancy Checks:**
- **Invalid Types**: Any type not in the valid list
- **Missing Types**: Empty type fields
- **⚠️ Type Combinations**: **DO NOT validate for "impossible" combinations** - You may modify typings in future versions for ROM hacking

### **Column 10: Catch Rate**
- **Expected Range**: 3-255
- **Common Values**: 45 (rare), 75 (uncommon), 120 (common), 255 (very common)
- **Discrepancy Check**: Values outside 3-255 range

### **Column 11: Base Experience**
- **Expected Range**: 0-600+
- **Pattern**: Usually increases with evolution stage
- **Discrepancy Check**: Negative values or extremely high values (>1000)

### **Column 12: EV Yields**
- **Format**: `(hp_ev atk_ev def_ev spd_ev spatk_ev spdef_ev)`
- **Expected Values**: 0, 1, 2, or 3 for each stat
- **Total EV Yield**: Should equal 1-3 total
- **Examples**: `(0 0 0 0 1 0)`, `(0 0 0 0 1 1)`, `(0 0 0 0 2 1)`

#### **Discrepancy Checks:**
- **Invalid EV Values**: Any value not 0, 1, 2, or 3
- **Total EV Mismatch**: Total should be 1-3, not 0 or >3
- **Missing Parentheses**: Should be enclosed in `()`

### **Columns 13-14: Held Items**
- **Column 13**: Item 1 (can be `???????` if none)
- **Column 14**: Item 2 (can be `???????` if none)
- **Valid Items**: Item names or `???????` for none
- **Discrepancy Check**: Invalid item names or corrupted text

### **Column 15: Gender Ratio**
- **Expected Values**:
  - `"100% Male"` - Male only
  - `"100% Female"` - Female only  
  - `"50% Male & 50% Female"` - Balanced
  - `"75% Male"` - Male biased
  - `"75% Female"` - Female biased
  - `"Genderless"` - No gender

#### **Discrepancy Checks:**
- **Invalid Ratios**: Percentages that don't add to 100%
- **Missing Quotes**: Should be enclosed in `""`
- **Corrupted Text**: Garbled or incomplete text

### **Column 16: Steps to Hatch**
- **Expected Range**: 5-40 (in cycles)
- **Common Values**: 10, 15, 20, 25
- **Discrepancy Check**: Values outside 5-40 range

### **Column 17: Base Happiness**
- **Expected Range**: 0-255
- **Common Values**: 50, 70, 140
- **Discrepancy Check**: Values outside 0-255 range

### **Column 18: Growth Rate**
- **Valid Values**: 
  - `"Medium Fast"`, `"Medium Slow"`, `"Fast"`, `"Slow"`
- **Discrepancy Check**: Any value not in the valid list

### **Columns 19-20: Egg Groups**
- **Column 19**: Primary Egg Group
- **Column 20**: Secondary Egg Group (can be same as primary)
- **Valid Groups**: Monster, Water1, Bug, Flying, Field, Fairy, Grass, Human-Like, Water3, Mineral, Amorphous, Water2, Ditto, Dragon, Undiscovered

#### **Discrepancy Checks:**
- **Invalid Groups**: Any group not in the valid list
- **Missing Groups**: Empty fields

### **Columns 21-22: Abilities**
- **Column 21**: Primary Ability
- **Column 22**: Secondary Ability (can be `-------` if none)

#### **⚠️ CRITICAL: Ability Numbering System**
- **Each ability corresponds to a number** - This is the main reference for the game to get abilities internally
- **The "data.abilities.name" table has "Stench" in it** - This is a known reference issue
- **This doesn't affect ROM hack gameplay** as abilities display fine, but it's important for understanding the data structure
- **Hidden abilities also use this numbering system** (Column 25)

#### **Expected**: Valid ability names or `-------`
#### **Discrepancy Check**: Invalid ability names or corrupted text

**Note**: You mentioned having an "abilities.txt" file with a fresh copy of abilities. This could be valuable for cross-referencing ability names with their internal numbers.

### **Column 23: Run Rate**
- **Expected Range**: 0-255
- **Common Values**: 0 (can't run), 100+ (can run)
- **Discrepancy Check**: Values outside 0-255 range

### **Column 24: Dex Color & Body Color**
- **Format**: `(Color boolean)`
- **Examples**: `(Red true)`, `(Red false)`
- **Valid Colors**: Red, Blue, Yellow, Green, Black, Brown, Purple, Gray, White, Pink
- **Boolean**: `true` or `false`

#### **Discrepancy Checks:**
- **Invalid Colors**: Any color not in the valid list
- **Invalid Boolean**: Any value not `true` or `false`
- **Missing Parentheses**: Should be enclosed in `()`

### **Column 25: Hidden Ability**
- **Expected**: Valid ability name or `-------` if none
- **⚠️ Uses same ability numbering system** as Columns 21-22
- **Discrepancy Check**: Invalid ability names or corrupted text

### **Column 26: Padding**
- **Expected**: Usually `0`
- **Discrepancy Check**: Any non-zero value (though this might be intentional)

---

## **🚨 Common Discrepancy Patterns**

### **1. Stat Value Issues**
- **Too Low**: Stats below expected minimums for evolution stage
- **Too High**: Stats above 255 (impossible)
- **Missing**: Empty stat fields
- **Decimals**: Stats with decimal points

### **2. Type Issues**
- **Invalid Types**: Types not in the valid list
- **Missing Types**: Empty type fields
- **⚠️ Type Combinations**: **DO NOT validate for "impossible" combinations** - You may modify typings for ROM hacking

### **3. Format Issues**
- **Missing Delimiters**: Missing `#` around names, missing parentheses
- **Corrupted Text**: Garbled or incomplete text fields
- **Extra Commas**: Incorrect comma separation

### **4. Range Issues**
- **Out of Bounds**: Values outside expected ranges
- **Negative Values**: Where they shouldn't exist
- **Extreme Values**: Unrealistically high or low values

### **5. Ability Issues**
- **Invalid Ability Names**: Abilities not in the valid list
- **Numbering Mismatches**: Ability names that don't correspond to expected internal numbers
- **Reference Issues**: Like "Stench" in the abilities table

---

## **🔧 How to Use This Guide**

### **For Data Validation:**
1. **Check Stat Ranges**: Ensure all stats are 1-255
2. **Verify Types**: Confirm types are valid (but don't restrict combinations)
3. **Validate EV Yields**: Check EV totals are 1-3
4. **Check Format**: Ensure proper delimiters and structure
5. **Verify Abilities**: Check ability names are valid (understanding the numbering system)

### **For Discrepancy Detection:**
1. **Compare Sources**: Compare data from different sources
2. **Look for Patterns**: Identify systematic issues
3. **Validate Logic**: Check if values make sense together
4. **Cross-Reference**: Use official sources to verify data
5. **Consider ROM Hacking**: Remember you may modify types and abilities

### **For Manual Correction:**
1. **Identify the Issue**: Use this guide to understand what's wrong
2. **Find Correct Values**: Reference official sources or base data
3. **Apply Fixes**: Correct the specific problematic fields
4. **Revalidate**: Run validation checks after corrections
5. **Document Changes**: Keep track of modifications for ROM hacking

---

## **📝 Example Discrepancy Analysis**

### **Example Entry:**
```
#Bulbasaur#, 45, 49, 49, 45, 65, 65, Grass, Poison, 45, 64, (0 0 0 0 1 0), ????????, ????????, "87% Male", 20, 50, "Medium Slow", Monster, Grass, 65, -------, 0, (Red true), 34, 0
```

### **Validation Results:**
- ✅ **Stats**: All within 1-255 range
- ✅ **Types**: Valid Grass/Poison combination (and valid for ROM hacking modifications)
- ✅ **EV Yield**: (0 0 0 0 1 0) = 1 total (valid)
- ✅ **Gender Ratio**: Valid "87% Male" format
- ✅ **Growth Rate**: Valid "Medium Slow"
- ✅ **Egg Groups**: Valid Monster/Grass combination

### **If This Had Issues:**
- **Invalid Stat**: `#Bulbasaur#, 999, 49, 49, 45, 65, 65, ...` (HP 999 > 255)
- **Invalid Type**: `#Bulbasaur#, 45, 49, 49, 45, 65, 65, InvalidType, Poison, ...`
- **Invalid EV**: `#Bulbasaur#, 45, 49, 49, 45, 65, 65, Grass, Poison, 45, 64, (5 0 0 0 1 0), ...` (EV 5 > 3)

---

## **🎯 Next Steps**

1. **Use this guide** when reviewing data from HMA
2. **Identify discrepancies** using the validation checks
3. **Document issues** for manual correction
4. **Establish workflow** for fixing problematic entries
5. **Consider ROM hacking modifications** when validating types and abilities

**This reference will help ensure data quality and consistency across all sources while supporting your ROM hacking goals!** ✅

---

## **⚠️ ROM Hacking Considerations**

### **Type Modifications:**
- **You may change Pokémon types** for balance or creative purposes
- **Don't restrict "impossible" combinations** - they might be intentional
- **Focus on valid type names** rather than combination logic

### **Ability Modifications:**
- **Understand the numbering system** - abilities correspond to internal numbers
- **Reference your abilities.txt file** for cross-checking
- **Be aware of table inconsistencies** like "Stench" in the abilities table
- **Hidden abilities use the same system** as regular abilities

### **Validation Approach:**
- **Validate format and ranges** (stats, EVs, etc.)
- **Validate individual values** (types, abilities, etc.)
- **Don't over-restrict** combinations that might be intentional modifications
- **Document your changes** for future reference
