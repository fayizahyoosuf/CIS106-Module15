# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 09:22:35 2026

@author: shama
"""

class Employee:
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = f"{first.lower()}.{last.lower()}@company.com"

    def fullname(self):
        return f"{self.first} {self.last}"

    def compute_bonus(self, rate):
        return rate * self.pay


class Manager(Employee):
    def long_term_bonus(self):
        return 0.40 * self.pay


# Instantiate two Employee objects
emp1 = Employee("Corey", "Schafer", 50000)
emp2 = Employee("Jane", "Doe", 60000)

# Instantiate two Manager objects
mgr1 = Manager("Sue", "Smith", 90000)
mgr2 = Manager("Mark", "Taylor", 105000)

print("--- EMPLOYEES ---")
for emp in (emp1, emp2):
    print(f"Employee:    {emp.fullname()}")
    print(f"Email:       {emp.email}")
    print(f"Salary:      ${emp.pay:,.2f}")
    print(f"Bonus (10%): ${emp.compute_bonus(0.10):,.2f}")
    print("-" * 30)

print("\n--- MANAGERS ---")
for mgr in (mgr1, mgr2):
    print(f"Manager:          {mgr.fullname()}")
    print(f"Email:            {mgr.email}")
    print(f"Salary:           ${mgr.pay:,.2f}")
    print(f"Bonus (10%):      ${mgr.compute_bonus(0.10):,.2f}")
    print(f"Long Term Bonus:  ${mgr.long_term_bonus():,.2f}")
    print("-" * 30)