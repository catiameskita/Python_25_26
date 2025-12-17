
def print_christmas_tree(height=10):
    # Print star
    print(" " * (height - 1) + "★")

    # Tree leaves
    for i in range(height):
        spaces = " " * (height - i - 1)
        leaves = "*" * (2 * i + 1)
        print(spaces + leaves)

    # Trunk
    trunk_width = 3
    trunk_height = 3
    for _ in range(trunk_height):
            print(" " * (height - trunk_width // 2 - 1) + "#" * trunk_width)

print_christmas_tree()
