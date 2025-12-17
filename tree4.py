
def emoji_tree(levels=10):
    import random
    bulbs = ["🎁", "🎀", "✨", "🎄", "⭐", "🧧", "🧸", "🍬", "🍭", "🔔"]
    leaf = "🌲"
    star = "⭐"
    trunk = "🪵"

    print(" " * (levels - 1) + star)
    for i in range(1, levels):
        width = 2 * i - 1
        row = "".join(random.choice([leaf] * 4 + bulbs) for _ in range(width))
        print(" " * (levels - i))    
        print(" " * (levels - i) + row)

    for _ in range(max(2, levels // 5)):
        print(" " * (levels - 1) + trunk)

if __name__ == "__main__":
    emoji_tree()