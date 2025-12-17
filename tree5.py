
import random

def christmas_tree(height=12, trunk_height=3, trunk_width=3, decor=None):
    """
    Print a centered ASCII Christmas tree.
    - height: number of leaf levels (≥ 3 recommended)
    - trunk_height: number of lines for the trunk
    - trunk_width: trunk width (auto-corrected to odd for centering)
    - decor: list of characters used for ornaments; defaults to ['*','o','+','^']
    """
    if decor is None:
        decor = ["*", "o", "+", "^"]

    # Ensure trunk width is odd for perfect centering
    trunk_width = trunk_width if trunk_width % 2 == 1 else trunk_width + 1

    # Top star
    print(" " * (height - 1) + "★")

    # Tree body
    for i in range(1, height):
        width = 2 * i - 1
        spaces = height - i
        row_chars = []
        # Mix leaves and random ornaments
        for _ in range(width):
            #            # 70% leaves, 30% ornaments
            ch = random.choice(["^"] * 7 + decor * 3)
            row_chars.append(ch)
        row = "".join(row_chars)
        print(" " * spaces + row)

    # Trunk
    for _ in range(trunk_height):
        print(" " * (height - (trunk_width // 2) - 1) + "#" * trunk_width)


if  __name__ == "__main__":  # Try tweaking these parameters:
    # height: overall size; trunk_height/width: base size; decor: ornament characters
 christmas_tree()