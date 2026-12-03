import random

# 1. Generate a random integer between 1 and 100 (inclusive)
rand_int = random.randint(1, 100)
print(f"Random Integer (1 to 100): {rand_int}")

# Sample list
colors = ["Red", "Blue", "Green", "Yellow", "Purple"]

# 2. Select a random element from the list
random_color = random.choice(colors)
print(f"Randomly selected color: {random_color}")

# 3. Shuffle the list elements
random.shuffle(colors)
print(f"Shuffled list: {colors}")
