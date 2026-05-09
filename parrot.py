class parrot:
    species="bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def sing(self,song):
        return song

ob=parrot("kaaallluu",4000)
ob2=parrot("PINKURAAM",4500000)

print(f"{ob.name} is {ob.age} years old and he is singing {ob.sing("lalaallaalal")}")

print(f"{ob2.name} is {ob2.age} years old and he is singing {ob2.sing("yayayayyaya")}")