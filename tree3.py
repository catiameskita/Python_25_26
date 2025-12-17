import random
import time
import os

def print_christmas_tree(height=10):
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BROWN = "\033[38;5;94m"
    RESET = "\033[0m"

    LIGHT_COLORS = [
        "\033[31m",  # red
        "\033[33m",  # yellow
        "\033[34m",  # blue
        "\033[35m",  # magenta
        "\033[36m",  # cyan
    ]

    # Clear screen
    os.system("cls" if os.name == "nt" else "clear")

    # Message
    print("Merry Christmas Sergii! 🎅")
    # Star
    print(" " * (height - 1) + YELLOW + "★" + RESET)

    # Tree with blinking lights
    for i in range(height):
        spaces = " " * (height - i - 1)
        row = ""
        for _ in range(2 * i + 1):
            if random.random() < 0.15:  # chance for a light
                row += random.choice(LIGHT_COLORS) + "●" + RESET
            else:
                row += GREEN + "*" + RESET
        print(spaces + row)

    # Trunk
    trunk_width = 3
    trunk_height = 3
    for _ in range(trunk_height):
        print(
            " " * (height - trunk_width // 2 - 1)
            + BROWN + "#" * trunk_width + RESET
        )

# Animation loop
try:
    while True:
        print_christmas_tree(12)
        time.sleep(0.6)
except KeyboardInterrupt:
    print("\n🎄 Merry Christmas!")
    