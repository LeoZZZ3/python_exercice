#Homme
#==== The goal of this exercise is to practice Object-Oriented Programming (OOP) concepts 
# by modeling a Human as a class. You will identify and define appropriate attributes 
# (properties) and methods (behaviors) that represent a real human.


# ==============================
# Human Breeding Game (OOP)
# ==============================

import random


# ----------- HUMAN CLASS -----------
class Human:
    def __init__(self, name, strength, intelligence, speed, stamina):
        self.name = name
        self.strength = strength
        self.intelligence = intelligence
        self.speed = speed
        self.stamina = stamina

    def score(self):
        return (self.strength + self.intelligence + self.speed + self.stamina) / 4

    def show(self):
        print(f"\n--- {self.name} ---")
        print("Strength:", self.strength)
        print("Intelligence:", self.intelligence)
        print("Speed:", self.speed)
        print("Stamina:", self.stamina)
        print("Score:", self.score())


# ----------- UNIVERSE CLASS -----------
class Universe:
    def __init__(self):
        self.humans = []

    def add_human(self, human):
        self.humans.append(human)
        print(f"\n{human.name} added to the universe.")

    def list_humans(self):
        if len(self.humans) == 0:
            print("\nNo humans in the universe yet.")
            return

        print("\n=== Humans in the Universe ===")
        for i, h in enumerate(self.humans):
            print(f"{i} -> {h.name} | score: {h.score()}")

    def create_human_from_input(self):
        print("\n--- Create a Human ---")
        name = input("Enter human name: ")

        strength = int(input("Enter strength (0-100): "))
        intelligence = int(input("Enter intelligence (0-100): "))
        speed = int(input("Enter speed (0-100): "))
        stamina = int(input("Enter stamina (0-100): "))

        human = Human(name, strength, intelligence, speed, stamina)
        self.add_human(human)

    def clamp(self, value, min_value=0, max_value=100):
        return max(min_value, min(max_value, value))

    def reproduce(self):
        if len(self.humans) < 2:
            print("\nNeed at least 2 humans to reproduce.")
            return

        self.list_humans()

        p1_index = int(input("\nChoose parent 1 index: "))
        p2_index = int(input("Choose parent 2 index: "))

        if (
            p1_index < 0 or p1_index >= len(self.humans)
            or p2_index < 0 or p2_index >= len(self.humans)
        ):
            print("\nInvalid index.")
            return

        if p1_index == p2_index:
            print("\nChoose two different parents.")
            return

        p1 = self.humans[p1_index]
        p2 = self.humans[p2_index]

        child_name = input("Enter child name: ")

        def mix(stat1, stat2):
            base = (stat1 + stat2) / 2
            mutation = random.randint(-5, 5)
            return self.clamp(int(round(base + mutation)))

        child = Human(
            child_name,
            mix(p1.strength, p2.strength),
            mix(p1.intelligence, p2.intelligence),
            mix(p1.speed, p2.speed),
            mix(p1.stamina, p2.stamina),
        )

        self.add_human(child)
        print("\nChild created!")
        child.show()

    def run(self):
        while True:
            print("\n=== MENU ===")
            print("1) Create a human")
            print("2) List humans")
            print("3) Reproduce two humans")
            print("4) Quit")

            choice = input("Your choice: ")

            if choice == "1":
                self.create_human_from_input()
            elif choice == "2":
                self.list_humans()
            elif choice == "3":
                self.reproduce()
            elif choice == "4":
                print("\nGoodbye!")
                break
            else:
                print("\nInvalid choice. Try again.")


# ----------- MAIN PROGRAM -----------
universe = Universe()
universe.run()
