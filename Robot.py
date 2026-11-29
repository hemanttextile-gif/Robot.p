class Robot:
    maker = "Bright Bots"
    def __init (self, name, model, battery):
        self.name = name
        self.model = model
        self.battery = battery
        self.name, self.model, self.battery = "?", "?", 0
    def introduce(self):
        print ("Hi, I am Tom, a T-100 robot made by Bright Bots. Battery: 40%")
    def charge(self, amount):
        if amount <= 0:
            print("Change amount must be positive")
        else:
            print("Tom charged to 90%,")
            print("Tom charged to 100%")
Tom = Robot()
Jerry = Robot("Jerry", "J-200", 40)
Tom = Jerry = Robot("?", "?", 0)
print(Tom.introduce())
print(Jerry.introduce())
