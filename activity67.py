class vehicle:
    def __init__(self,max_speed,mileage):
        self.max_speed = max_speed
        self.mileage = mileage
ModelX = vehicle(240, 18)
print("Model Max speed:",ModelX.max_speed)
print("Model mileage:",ModelX.mileage)