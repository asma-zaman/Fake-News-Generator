import random

subjects = [
    "Shakib Khan",
    "Bubly",
    "Mustafiz",
    "Sakib al Hasan",
    "Kabila Polash",
    "Somya Sarkar",
    "Apu Biswas",
    "Nahid Islam",
]

actions = [
    "is eating",
    "blocked someone",
    "is dancing crazily",
    "is resting",
    "got angry",
    "gave a sudden slap",
    "is taking a bath",
    "gave a kick",
    "canceled the flight for Mithila",
]

places_of_action = [
    "at the Zoo",
    "on Facebook",
    "at DU's dirty pond",
    "in the USA",
    "on someone's ugly face",
    "on the backside",
    "at night",
    "in a secret room",
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places_of_action)

    headline = f"Breaking News: {subject} {action} {place}!"
    print("\n" + headline)

    user_input = input("\nWanna see another hot gossip!!!!! (yes/no): ").strip().lower()
    if user_input == "no":
        break

print("\nHad enough fun? Now go do something productive. Don't be a gossip aunty... 😏")
