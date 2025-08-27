import random

# Define category-specific data
categories = {
    "sports": {
        "subjects": [
            "Sakib Al Hasan",
            "Mustafiz",
            "Somya Sarkar",
            "Tamim Iqbal",
            "Mashrafe Mortaza",
        ],
        "actions": [
            "hit a six",
            "missed the ball",
            "argued with the umpire",
            "scored a century",
            "got injured",
        ],
        "places": [
            "at Sher-e-Bangla Stadium",
            "during the World Cup",
            "in a press conference",
            "on the practice ground",
            "in the locker room",
        ],
    },
    "politics": {
        "subjects": [
            "The Prime Minister",
            "An MP from Dhaka",
            "Opposition Leader",
            "Election Commissioner",
            "Mayor of Chittagong",
        ],
        "actions": [
            "announced a new policy",
            "got into a heated debate",
            "denied corruption allegations",
            "protested at parliament",
            "launched a campaign",
        ],
        "places": [
            "at the National Parliament",
            "on national TV",
            "during a rally",
            "at a secret meeting",
            "on Twitter",
        ],
    },
    "entertainment": {
        "subjects": [
            "Shakib Khan",
            "Bubly",
            "Apu Biswas",
            "Kabila Polash",
            "Hero Alom",
        ],
        "actions": [
            "is dancing on a rooftop",
            "leaked a new music video",
            "slapped a co-actor",
            "got into a scandal",
            "revealed a shocking secret",
        ],
        "places": [
            "on Facebook Live",
            "at a film shoot",
            "during an interview",
            "on the red carpet",
            "at a nightclub",
        ],
    }
}

# Get user input for category
while True:
    print("\nChoose a news category:")
    for key in categories:
        print(f" - {key}")
    
    selected_category = input("Enter category (or type 'exit' to quit): ").strip().lower()

    if selected_category == "exit":
        break
    elif selected_category not in categories:
        print("Invalid category. Try again.")
        continue

    # Generate a headline from the selected category
    data = categories[selected_category]
    subject = random.choice(data["subjects"])
    action = random.choice(data["actions"])
    place = random.choice(data["places"])

    headline = f"Breaking {selected_category.title()} News: {subject} {action} {place}!"
    print("\n" + headline)

    user_input = input("\nWanna see another hot gossip? (yes/no): ").strip().lower()
    if user_input == "no":
        break

print("\nThat’s enough gossip for now! Go do something useful 😄")
