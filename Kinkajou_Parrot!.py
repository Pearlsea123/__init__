#======================================= Kinkajou AS a Parrot ====================================== 
print("======================================= Kinkajou AS a Parrot ====================================== ")

class Aves:
    species= "Parrot"
    def __init__(self, name, age):
        self.name= name
        self.age = age

Kinkajou= Aves("Kinkajou", 3 )
Tamarin= Aves("Tamarin", 4)
print("Poor Tamarin is blind but she is very strong and helped Queen Glory become Queen")
print("Kinkajou was a dragon but i turned her into a parrot who is brigth pink and yellow she is {} years old".format(Kinkajou.age))
print("Tamarin is a brave strong and blind Rainwing and i lso turned he into a parrot who is pastel blu and yellow she is {} years old".format(Tamarin.age))