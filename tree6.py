def print_christmas_tree(height=10):
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BROWN = "\033[38;5;94m"
    RESET = "\033[0m"

    # Star
    print(" " * (height - 1) + YELLOW + "★" + RESET)

    # Tree leaves
    for i in range(height):
        spaces = " " * (height - i - 1)
        leaves = "*" * (2 * i + 1)
        print(spaces + GREEN + leaves + RESET)

    # Trunk
    trunk_width = 3
    trunk_height = 3
    for _ in range(trunk_height):
        print(
            " " * (height - trunk_width // 2 - 1)
            + BROWN + "#" * trunk_width + RESET
        )

print_christmas_tree()
print ("Merry Christmas and Happy New Year Shaurav!")