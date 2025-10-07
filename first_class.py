class ThisIsAnAnimal:
    pass

animal = ThisIsAnAnimal()

class Animal:
    def __init__(self, fur_color):
        self.property_1 = "Something"
        self.this_list = ['Kane', 'Bobon', 'Cutia']
        self.fur_color = fur_color

    def add_name(self, name):
        self.this_list.append(name)
        return self.this_list

    @property
    def get_gully(self):
        return self.this_list[2]

class HouseCat(Animal):
    def __init__(self, fur_color):
        super().__init__(fur_color)  # Memanggil konstruktor dari Animal
        print(f"Fur Color {fur_color} was saved to the class object")

    def speak(self):
        print("I am speak")  # Perbaikan dari 'sepak'

# Tes kode
# Perbaikan: konstruktor Animal sekarang butuh argumen fur_color
the_animal = Animal("Gray")
print(the_animal.property_1)
print(the_animal.get_gully)

the_animal.add_name("Rhuubar")
print(the_animal.this_list)

# Tes subclass
cat = HouseCat("Orange")
cat.speak()
cat.add_name("Meowster")
print(cat.this_list)