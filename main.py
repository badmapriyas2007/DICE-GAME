import random

print("🎲 Welcome to Dice Game (Player vs Computer)")

while True:
    input("\nPress Enter to roll the dice...")

    # Player roll
    player = random.randint(1, 6)
    print("🧑 You rolled:", player)

    # Computer roll
    computer = random.randint(1, 6)
    print("💻 Computer rolled:", computer)

    # Result
    if player > computer:
        print("🎉 You Win!")
    elif player < computer:
        print("😢 Computer Wins!")
    else:
        print("🤝 It's a Draw!")

    # Play again?
    choice = input("\nPlay again? (yes/no): ").lower()
    if choice != "yes":
        print("🙏 Thanks for playing!")
        break
