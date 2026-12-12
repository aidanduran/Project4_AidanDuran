import random
import matplotlib.pyplot as plt
from pathlib import Path

class SpaceExplorer:
    def __init__(self, explorer_name):
        self.explorer_name = explorer_name
        self.planets = [
            "Mars",
            "Jupiter",
            "Saturn",
            "Neptune",
            "Venus",
            "Mercury",
        ]
        self.other_objects = [
            "Star",
            "Moon",
            "Comet",
            "Asteroid",
            "TinCan",
        ]
        self.discoveries = []
        self.colors = [
            "Black",
            "Blue",
            "Purple",
            "Pink",
            "Gray",
        ]
    def explore(self):
        random_discovery = random.choice(self.planets + self.other_objects)
        random_color = random.choice(self.colors)
        self.discoveries.append(random_discovery)
        print(f"You discovered a {random_discovery}!")
        print(f"Discovery color: {random_color}")
    def view_discoveries(self):
        if len(self.discoveries) == 0:
            print("You have not discovered anything yet.")
        else:
            print("\nDiscoveries:")
            for discovery in self.discoveries:
                print(discovery)
    def display_space(self):
        if len(self.discoveries) == 0:
            print("Explore space first to discover objects!")
            return
        plt.figure(figsize=(12, 8))
        ax = plt.gca()
        ax.set_facecolor("midnightblue")
        # Draw background stars first
        for i in range(60):
            x = random.randint(0, 100)
            y = random.randint(0, 100)
            plt.scatter(x, y, color="white", s=12)
        # Draw the discovered space objects
        for i in range(len(self.discoveries)):
            x = random.randint(10, 90)
            y = random.randint(15, 85)
            color = random.choice(self.colors)
            # Use much larger circles
            size = random.randint(1800, 3500)
            plt.scatter(
                x, y,
                s=size,
                color=color,
                edgecolors="white",
                linewidths=2,
                zorder=2
            )
            # Larger labels underneath each object
            plt.text(
                x, y - 12,
                self.discoveries[i],
                color="white",
                ha="center",
                fontsize=12,
                fontweight="bold",
                zorder=3
            )
        plt.title(
            self.explorer_name + "'s Space Discoveries",
            color="white",
            fontsize=20,
            fontweight="bold",
            pad=20
        )

        plt.xlim(0, 100)
        plt.ylim(0, 100)
        plt.axis("off")
        plt.tight_layout()
        plt.show()
    def save_discoveries(self):
        discoveries_file = Path("space_discoveries.txt")
        with discoveries_file.open("w") as discovery_file:
            discovery_file.write(f"Explorer: {self.explorer_name}\n")
            discovery_file.write("Discoveries:\n")
            for discovery in self.discoveries:
                discovery_file.write(f"{discovery}\n")
        print("Your discoveries were saved to space_discoveries.txt")

def main():
    name = input("Please enter your name: ")
    explorer = SpaceExplorer(name)
    print(f"Welcome {name}!")
    choice = ""
    while choice != "4":
        print("\nSpace Explorer Game")
        print("1. Explore space")
        print("2. View discoveries")
        print("3. Display space scene")
        print("4. Save and quit")

        choice = input("Enter your choice: ")
        if choice == "1":
            explorer.explore()
        elif choice == "2":
            explorer.view_discoveries()
        elif choice == "3":
            explorer.display_space()
        elif choice == "4":
            explorer.save_discoveries()
            explorer.display_space()
            print("Your mission is now complete!")
        else:
            print("Please enter a valid choice")

main()

