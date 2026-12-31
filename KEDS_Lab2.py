knowledge = {}

n = int(input("Enter number of animals: "))

for i in range(n):
    animal = input("Enter animal name: ")
    category = input("Enter animal category: ")
    knowledge[animal] = category

print("Acquired Knowledge:", knowledge)

search = input("Enter animal to search: ")

if search in knowledge:
    print("Category:", knowledge[search])
else:
    print("Knowledge not available")
