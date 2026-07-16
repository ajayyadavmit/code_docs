import random

# Random float: 0.0 <= x < 1.0
print(random.random())          # 0.548981...

# Random float in range [a, b]
print(random.uniform(1.5, 10.5))  # 7.328...

# Random integer in range [a, b]
print(random.randint(1, 10))    # 5, 8, 3, etc.

# Choose random element from sequence
colors = ['red', 'green', 'blue', 'yellow']
print(random.choice(colors))    # 'green'

# Choose multiple unique elements (no replacement)
print(random.sample(colors, 2))  # ['blue', 'red']

# Choose multiple elements (with replacement)
print(random.choices(colors, k=3))  # ['red', 'red', 'blue']

# Shuffle a list IN PLACE
cards = ['A', 'K', 'Q', 'J', '10']
random.shuffle(cards)           # ['K', '10', 'A', 'J', 'Q']
print(cards)

# Get random index
print(random.randrange(10))     # 0-9
print(random.randrange(1, 10))  # 1-9
print(random.randrange(1, 10, 2))  # 1,3,5,7,9

5. Controlling Randomness (Seeding)
python
# Seed for reproducible randomness
random.seed(42)                 # Same seed → same sequence
print(random.random())          # 0.639426...
print(random.random())          # 0.025010...

random.seed(42)                 # Reset with same seed
print(random.random())          # 0.639426... (same as above!)

# Seed with system time (default)
random.seed()                   # Uses system time

# SEED COntrol RANDOMNESS Values. 

