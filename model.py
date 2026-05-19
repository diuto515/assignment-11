import requests
class TV:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self.is_on = False
        self.volume = 10

    def turn_on(self):
        if not self.is_on:
            self.is_on = True
            print(f"{self.brand} {self.model} is now ON.")
        else:
            print(f"{self.brand} {self.model} is already ON.")

    def turn_off(self):
        if self.is_on:
            self.is_on = False
            print(f"{self.brand} {self.model} is now OFF.")
        else:
            print(f"{self.brand} {self.model} is already OFF.")

    def increase_volume(self):
        if self.is_on:
            self.volume += 1
            print(f"Volume increased to {self.volume}.")
        else:
            print("Please turn on the TV first.")

    def decrease_volume(self):
        if self.is_on and self.volume > 0:
            self.volume -= 1
            print(f"Volume decreased to {self.volume}.")
        elif not self.is_on:
            print("Please turn on the TV first.")
        else:
            print("Volume is already at minimum.")