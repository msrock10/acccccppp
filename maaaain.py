class Dog:
    species = "Canis Familiaris"   
    def __init__(self, breed, name):
        self.breed = breed         
        self.name = name           

    def display(self):
        print("Name:", self.name)
        print("Breed:", self.breed)
        print("Species:", Dog.species)
        print()

dog1 = Dog("German Shepherd", "Max")
dog2 = Dog("Labrador", "Buddy")


dog1.display()
dog2.display()