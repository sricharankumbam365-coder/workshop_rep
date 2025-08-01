w = float(input("Weight (kg): "))
h = float(input("Height (m): "))
bmi = w / (h * h)
if bmi < 18.5:
    status = "Underweight"
elif bmi < 25:
    status = "Normal"
elif bmi < 30:
    status = "Overweight"
else:
    status = "Obese"
print("BMI:", bmi, status)
