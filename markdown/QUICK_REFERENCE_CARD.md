# 🚀 Quick Reference Card - Pokémon Data Validation

## **📊 Essential Value Ranges**

### **Base Stats (Columns 2-7)**
- **HP**: 1-255 (typically 20-255)
- **Attack**: 5-255 (typically 10-255)  
- **Defense**: 5-255 (typically 10-255)
- **Speed**: 5-255 (typically 10-255)
- **Sp. Atk**: 10-255 (typically 20-255)
- **Sp. Def**: 10-255 (typically 20-255)

### **Other Critical Values**
- **Catch Rate**: 3-255
- **Base Exp**: 0-600+
- **Steps to Hatch**: 5-40
- **Base Happiness**: 0-255
- **Run Rate**: 0-255

---

## **🔍 Quick Discrepancy Checks**

### **🚨 Red Flags (Immediate Issues)**
- Stats > 255 or < 1
- Missing `#` around Pokémon names
- Invalid types (not in type list)
- EV yields > 3 or total ≠ 1-3
- Missing parentheses around EV values

### **⚠️ Yellow Flags (Suspicious)**
- Stats that seem too low for evolution stage
- Missing or corrupted text fields
- Values outside expected ranges

### **🟡 ROM Hacking Notes**
- **Don't restrict type combinations** - you may modify them
- **Abilities use numbering system** - each name corresponds to internal number
- **Focus on valid individual values** rather than "impossible" combinations

---

## **✅ Valid Values Reference**

### **Types (18 total)**
Normal, Fire, Water, Electric, Grass, Ice, Fighting, Poison, Ground, Flying, Psychic, Bug, Rock, Ghost, Dragon, Dark, Steel, Fairy

### **Growth Rates (4 total)**
Medium Fast, Medium Slow, Fast, Slow

### **Egg Groups (15 total)**
Monster, Water1, Bug, Flying, Field, Fairy, Grass, Human-Like, Water3, Mineral, Amorphous, Water2, Ditto, Dragon, Undiscovered

### **Gender Ratios**
100% Male, 100% Female, 50% Male & 50% Female, 75% Male, 75% Female, Genderless

---

## **🔧 Format Validation**

### **Pokémon Name**
- Must be: `#Name#`
- Example: `#Bulbasaur#`

### **EV Yields**
- Must be: `(hp atk def spd spatk spdef)`
- Each value: 0, 1, 2, or 3
- Total must equal 1-3

### **Gender Ratio**
- Must be: `"Percentage% Gender"`
- Example: `"87% Male"`

### **Dex Color**
- Must be: `(Color boolean)`
- Example: `(Red true)`

---

## **⚠️ ROM Hacking Considerations**

### **Type Validation:**
- ✅ Check individual types are valid names
- ❌ Don't restrict type combinations
- 🎯 You may modify types for balance/creativity

### **Ability Validation:**
- ✅ Check ability names are valid
- 🔢 Remember abilities correspond to internal numbers
- 📁 Reference your abilities.txt file for cross-checking
- ⚠️ Be aware of table inconsistencies (like "Stench")

---

## **📝 Quick Validation Steps**

1. **Check Stats**: All 1-255?
2. **Check Types**: Valid type names? (don't restrict combinations)
3. **Check EV Total**: Sum = 1-3?
4. **Check Format**: Proper delimiters?
5. **Check Ranges**: Values in expected bounds?
6. **Check Abilities**: Valid names? (consider numbering system)

---

## **🎯 Use This Card When:**
- Reviewing HMA data
- Comparing data sources
- Validating custom modifications
- Spot-checking for errors
- Quick format verification
- **ROM hacking modifications**

**Keep this handy for rapid validation!** ⚡

---

## **🔍 Special Notes for ROM Hacking**

- **Types**: Validate names, not combinations
- **Abilities**: Understand the numbering system
- **Modifications**: Document your changes
- **Validation**: Focus on format and ranges, not "impossible" values
- **Reference**: Use your abilities.txt file for cross-checking
