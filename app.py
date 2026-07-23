import random
from datetime import datetime

# Lists of fortunes and jokes
fortunes = [
    "A thrilling time is in your immediate future!",
    "Your code will compile on the first try today.",
    "An unexpected automated task will save you hours of work!",
    "Great things take time—keep building your AI portfolio!",
    "I survived another day of learning n8n!",
    "Every workflow you finish makes Future Chan a little stronger.",
    "My laptop fan is my biggest supporter—it cheers loudly every time I study."
]

jokes = [
    "Why do programmers prefer dark mode? ...Because light attracts bugs!",
    "How many programmers does it take to change a lightbulb? ...None, that's a hardware problem.",
    "There are 10 types of people in the world: those who understand binary, and those who don't."
]

# Pick a random fortune and joke
selected_fortune = random.choice(fortunes)
selected_joke = random.choice(jokes)
current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Format the message
message = f"""
======================================
🥠 YOUR DAILY FORTUNE & JOKE 🥠
Generated on: {current_time}
======================================

Fortune: {selected_fortune}

Joke: {selected_joke}
======================================
"""

# Print to the screen
print(message)

# Save to a local text file
with open("my_daily_fortune.txt", "w", encoding="utf-8") as file:
    file.write(message)

print("✨ Successfully saved your fortune to 'my_daily_fortune.txt'!")
