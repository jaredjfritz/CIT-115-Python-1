# Jared Fritz
# Planetary Weights
# While it's unrelated to actually coding in Python, I liked learning about how weights compare on different planets!
#
# I struggled the most with the String formatting because I still don't fully understand how the syntax for that works.
#
# For the formatting, I added 20 characters of padding on the left side so everything lined up, because each line had a different amount of characters. For the
# right side, I just formatted it as instructed in the assignment instructions.
#
# 3 things I learned:
# 1. How string formatting works in Python (for the most part)
# 2. The print function and how it automatically adds a new line after it
# 3. The importance of using constants instead of magic numbers (this was more from the lesson material than the project though)


# Constants: (SGF short for Surface Gravity Factor)
MERCURY_SGF = 0.38
VENUS_SGF = 0.91
MOON_SGF = 0.165
MARS_SGF = 0.38
JUPITER_SGF = 2.34
SATURN_SGF = 0.93
URANUS_SGF = 0.92
NEPTUNE_SGF = 1.12
PLUTO_SGF = 0.066


# Intro and asking for input
print("Welcome to the Inter Planetary Weight Calculator!")
sNameJF = input("What is your name?: ")
fEarthWeightJF = float(input("Please enter your weight here on Earth (in pounds): "))
print(sNameJF, "the following is what you weigh on the Solar System\'s planets! (also the Moon)")


# Calculating and displaying the weight for each planet [print(planet name, calculation)]
print('{:20}'.format("Weight on Mercury: "), format(fEarthWeightJF * MERCURY_SGF, "10.2f"))

print('{:20}'.format("Weight on Venus: "), format(fEarthWeightJF * VENUS_SGF, "10.2f"))

print('{:20}'.format("Weight on Moon: "), format(fEarthWeightJF * MOON_SGF, "10.2f"))

print('{:20}'.format("Weight on Mars: "), format(fEarthWeightJF * MARS_SGF, "10.2f"))

print('{:20}'.format("Weight on Jupiter: "), format(fEarthWeightJF * JUPITER_SGF, "10.2f"))

print('{:20}'.format("Weight on Saturn: "), format(fEarthWeightJF * SATURN_SGF, "10.2f"))

print('{:20}'.format("Weight on Uranus: "), format(fEarthWeightJF * URANUS_SGF, "10.2f"))

print('{:20}'.format("Weight on Neptune: "), format(fEarthWeightJF * NEPTUNE_SGF, "10.2f"))

print('{:20}'.format("Weight on Pluto: "), format(fEarthWeightJF * PLUTO_SGF, "10.2f"))