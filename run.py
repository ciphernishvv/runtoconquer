import json
import os

if not os.path.exists("streets_data.json"):
    with open("streets_data.json", "w") as file:
        json.dump({}, file)

with open("streets_data.json", "r") as file:
    streets = json.load(file)

name = input("Enter your name: ")
street = input("Enter street name: ")
distance = float(input("Enter distance you ran (km): "))

if street not in streets:
    streets[street] = {"owner": name, "distance": distance}
    print(f"You conquered {street}!")

else:
    if distance > streets[street]["distance"]:
        print(f"You conquered {street} from {streets[street]['owner']}!")
        streets[street] = {"owner": name, "distance": distance}
    else:
        print(f"{streets[street]['owner']} still owns {street}.")

with open("streets_data.json", "w") as file:
    json.dump(streets, file)
