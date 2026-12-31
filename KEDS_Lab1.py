knowledge = {
    "Dog": {"type": "Mammal", "legs": 4},
    "Cat": {"type": "Mammal", "legs": 4},
    "Parrot": {"type": "Bird", "legs": 2},
    "Snake": {"type": "Reptile", "legs": 0}
}

animal = input("Enter an animal: ").capitalize()

if animal in knowledge:
    print("Animal:", animal)
    print("Type:", knowledge[animal]["type"])
    print("Number of legs:", knowledge[animal]["legs"])

    if knowledge[animal]["type"] == "Mammal":
        print("Inference: It is a warm-blooded animal.")
else:
    print("Knowledge not available")
