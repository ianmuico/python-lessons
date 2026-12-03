'''
BMI calculator & interpreter

- Computes the BMI score base on person's weight and height
- Use conditional statement to intepret the BMI score intro categories
    - Underweight : < 18.5
    - Normal weight : 18.8 to 24.9
    - Overweight : 25 to 29.9
    - Obese : 30+
- Print MBI score and interpretation
'''


class BMI_calc:
    def __init__(self, weight:float, height:float):
        self.weight = weight
        self.height = height

    def bmi(self):
        return round(self.weight / self.height ** 2, 1)

    def category(self):
        bmi_category = self.bmi()
        if bmi_category < 18.5:
            return "Underweight"
        elif bmi_category < 25.0:
            return "Normal weight"
        elif bmi_category < 30.0:
            return "Overweight"
        return "Obese"
    
    def report(self):
        return print(f"BMI: {self.bmi()} ({self.category()})")

weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in m: "))

calc = BMI_calc(weight, height)
calc.report()
