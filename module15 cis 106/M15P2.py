# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 09:41:51 2026

@author: shama
"""

class Car:
    def __init__(self, make, model, sticker_price):
        self._make = make
        self._model = model
        self._sticker_price = sticker_price

    def make(self):
        return self._make

    def model(self):
        return self._model

    def sticker_price(self):
        return self._sticker_price

    def discount_price(self):
        return self._sticker_price * 0.90


class Sportcar(Car):
    def __init__(self, make, model, sticker_price):
        super().__init__(make, model, sticker_price)
        self._sport_wheels = "N"
        self._sport_engine = "N"
        self._sport_interior = "N"

    def SportWheels(self, option):
        self._sport_wheels = option.upper()

    def SportEngine(self, option):
        self._sport_engine = option.upper()

    def SportInterior(self, option):
        self._sport_interior = option.upper()

    def updated_price(self):
        price = self.discount_price()
        if self._sport_wheels == "Y":
            price += 1000.00
        if self._sport_engine == "Y":
            price += 3000.00
        if self._sport_interior == "Y":
            price += 2000.00
        return price


# Instantiate two Car objects
car1 = Car("Toyota", "Camry", 30000.00)
car2 = Car("Honda", "Civic", 25000.00)

print("--- STANDARD CARS ---")
for car in (car1, car2):
    print(f"Car:            {car.make()} {car.model()}")
    print(f"Sticker Price:  ${car.sticker_price():,.2f}")
    print(f"Discount Price: ${car.discount_price():,.2f}")
    print("-" * 35)

# Instantiate two Sportcar objects and test all 8 combinations of options
sport1 = Sportcar("Ford", "Mustang", 40000.00)
sport2 = Sportcar("Chevrolet", "Corvette", 60000.00)

combinations = (
    ("N", "N", "N"),
    ("Y", "N", "N"),
    ("N", "Y", "N"),
    ("N", "N", "Y"),
    ("Y", "Y", "N"),
    ("Y", "N", "Y"),
    ("N", "Y", "Y"),
    ("Y", "Y", "Y"),
)

print("\n--- SPORTCARS (ALL OPTION COMBINATIONS) ---")
for idx, (w, e, i) in enumerate(combinations):
    sc = sport1 if idx < 4 else sport2
    sc.SportWheels(w)
    sc.SportEngine(e)
    sc.SportInterior(i)
    print(f"Sportcar:       {sc.make()} {sc.model()}")
    print(f"Sticker Price:  ${sc.sticker_price():,.2f}")
    print(f"Discount Price: ${sc.discount_price():,.2f}")
    print(f"Options (W/E/I): {w} / {e} / {i}")
    print(f"Updated Price:  ${sc.updated_price():,.2f}")
    print("-" * 35)