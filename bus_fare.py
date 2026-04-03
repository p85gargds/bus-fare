class vehicle:
    def __init__(self, fare):
        self.fare = fare
class bus(vehicle):
    def __init__(self, fare):
        super().__init__(fare)
    
school_bus = bus(100)
print("The bus fare is: ", school_bus.fare)

    