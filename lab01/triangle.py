def print_triangle(character, lines):
    for line in range(1, lines + 1):
        print(character * line)

print_triangle(character="@", lines=8)
print_triangle(character="&", lines=13)
print_triangle(character="o", lines=5)
