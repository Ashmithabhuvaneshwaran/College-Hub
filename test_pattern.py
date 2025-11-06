import re

line = 'Dr. S. Ramkumar'
pattern = r'^[A-Z\s,\.]{15,}$'

print(f"Line: '{line}'")
print(f"Length: {len(line)}")
print(f"Pattern: {pattern}")
print(f"Matches: {bool(re.match(pattern, line))}")
print(f"Characters in line:")
for i, char in enumerate(line):
    print(f"  {i}: '{char}' - Upper: {char.isupper()}, Lower: {char.islower()}, Space: {char == ' '}, Dot: {char == '.'}")
