import json, os
class Traveler:
    def __init__(self, name, country, destination=[]):
        self.name = name
        self.country = country
        self.destination = destination

    def location(self):
        print(f"{self.name} is currently in {self.country}")

    def travel(self, travelDestination):
        self.destination = travelDestination
        print(f"{self.name} went from {self.country} to {self.destination}")

class Person(Traveler):
    pass

p1 = Person("Hana", "Slovenija")

p1.location()

p1.travel("USA")
p1.travel("Japan")
