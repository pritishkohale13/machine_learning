import random

subjects = ["Shahrukh Khan","Virat Kholi","Nirmala Sitharaman","A Mumbai Cat","A Group of Monkeys","Prime Minister","Auto Rickshaw Driver from Delhi"]

actions = ["launches","cancels","dances with","eats","declares war on","orders","celebrates"]

places_of_things = ["at Red Fort","in Mumbai Local Train","a plate of samosa","inside parliament","at Ganga Ghat","during IPL Match","at India Gate"]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_of_thing = random.choice(places_of_things)

    headline = f"BREAKING NEWS: {subject} {action} {place_of_thing}"
    print("\n" + headline)

    user_input = input("\n Do you want another headline? (yes/no)").strip().lower()
    if user_input == "no":
        break
print("\n Thanks for using the fake news headline generator")