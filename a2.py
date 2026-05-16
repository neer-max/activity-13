class Vehicle:
    def __init__(self,name, max_speed, mileage):
        self.name= name
        self.max_speed= max_speed
        self.mileage= mileage

modelX = Vehicle("BMW", 240, 18)
print("Name:", modelX.name)
print("Model Max Speed:", modelX.max_speed)
print("Model Mileage:", modelX.mileage)