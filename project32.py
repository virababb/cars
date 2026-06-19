class Ferrari:
    def __init__(self,maxspeed,fuel):

        self.maxspeed = maxspeed
        self.fuel = fuel

GTS = Ferrari(205,"Hybrid")

print("\nFerrari  296 GTS Max speed is", GTS.maxspeed)
print("Ferrari 296 GTS Fuel type is", GTS.fuel)



class BMW:
    def __init__(self,maxspeed,fuel):

        self.maxspeed = maxspeed
        self.fuel = fuel

M4 = BMW(155,"Petrol")

print("\nBMW M4 Max speed is", M4.maxspeed)
print("BMW M4 296 GTS Fuel type is", M4.fuel)
