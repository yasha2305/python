import random

moods = {
    "happy": ("yellow", "Save one good thing about today."),
    "tired": ("soft blue", "Take three slow breaths."),
    "stressed": ("green", "Step away from your screen for one minute."),
    "curious": ("purple", "Look up one thing you’ve wondered about."),
    "sad": ("warm orange", "Play a song that feels comforting."),
}

print("Mood-to-Color")
print("Available moods:", ", ".join(moods))

mood = input("How are you feeling? ").strip().lower()

if mood in moods:
    color, suggestion = moods[mood]
    print(f"\nYour color is {color}.")
    print(f"Small idea: {suggestion}")
else:
    color, suggestion = random.choice(list(moods.values()))
    print("\nI don’t know that mood yet, so here’s a surprise:")
    print(f"Your color is {color}.")
    print(f"Small idea: {suggestion}")