print("Choose your weight unit:")
print("1. Kilograms (kg)")
print("2. Pounds (lb)")

weight_choice = int(input("Select an option (1 or 2): "))

while weight_choice != 1 and weight_choice != 2:
    weight_choice = int(input("Select an option (1 or 2): "))

if weight_choice == 1:
    weight = float(input("Enter your weight (kg): "))

elif weight_choice == 2:
    pounds = float(input("Enter your weight (lb): "))
    weight = pounds * 0.453592

print("How would you like to enter your height?")
print("1. Feet and inches")
print("2. Centimeters (cm)")

height_choice = int(input("Select an option (1 or 2): "))

while height_choice != 1 and height_choice != 2:
    height_choice = int(input("Select an option (1 or 2): "))

if height_choice == 1:
    feet = float(input("Enter height feet: "))
    inch = float(input("Enter height inches: "))
    cm = (feet * 30.48) + (inch * 2.54)
elif height_choice == 2:
    height = float(input("Enter Your Height (cm): "))
    cm = height

age = int(input("Enter Your Age :"))

print("Select your physical activity level:")
print("1. Little or no physical activity")
print("2. Light activity (1-3 workouts weekly)")
print("3. Moderate activity (4-5 workouts weekly)")
print("4. High activity (daily exercise)")
print("5. Very high activity (intense training 6-7 days)")
print("6. Extremely high activity (hard training or labor work)")

choice = int(input("Enter option number (1-6): "))

while choice not in range(1,7):
    choice = int(input("Enter option number (1-6): "))

gender = input("Select Your Gender Male / Female : ").strip().lower()

while gender != 'male' and gender != 'female':
    gender = input("Select Your Gender Male / Female : ").strip().lower()

print("What is your fitness goal?")
print("1. Maintain weight")
print("2. Lose weight")
print("3. Gain weight")

goal = int(input("Enter your choice (1-3): "))

while goal not in range(1,4):
    goal = int(input("Enter your choice (1-3): "))


if gender == "male":

    cal1 = (10*weight)
    cal2 = (6.25*cm)
    cal3 = (5*age)


    totalcal = (cal1 + cal2 - cal3 +5)


    if choice == 1:
        maintenance_cal = totalcal * 1.2
    elif choice == 2:
        maintenance_cal = totalcal * 1.375
    elif choice == 3:
        maintenance_cal = totalcal * 1.465
    elif choice == 4:
        maintenance_cal = totalcal * 1.55
    elif choice == 5:
        maintenance_cal = totalcal * 1.725
    elif choice == 6:
        maintenance_cal = totalcal * 1.9
    
    maintenance_cal = int(round(maintenance_cal))

        
    one_gram_protein_cal = 4
    one_gram_carb_cal = 4
    one_gram_fat_cal = 9

    protein_intake = weight * 2
    protein_intake = int(round(protein_intake))

    protein_cal = protein_intake * one_gram_protein_cal
    protein_cal = int(round(protein_cal))


    fat_intake = weight * 0.8
    fat_intake = int(round(fat_intake))

    fat_cal = fat_intake * one_gram_fat_cal
    fat_cal = int(round(fat_cal))

    carbs_cal = maintenance_cal - protein_cal - fat_cal
    carbs_cal = int(round(carbs_cal))

    carbs_intake = carbs_cal / one_gram_carb_cal
    carbs_intake = int(round(carbs_intake))

    Mild_weight_loss = maintenance_cal - 250
    Weight_loss = maintenance_cal - 500
    Mild_weight_loss = maintenance_cal - 250
    Extreme_weight_loss = maintenance_cal - 1000

    weightgain = maintenance_cal + 250
    moderate_gain = maintenance_cal + 500
    aggressive_gain = maintenance_cal + 750

    print("================= Your Result =================")

    if goal == 2:
        print("=============Weight lose Options===========")
        print("=" * 47)
        print(f"Maintenance Calories : {maintenance_cal} kcal 100%")
        print(f"Mild weight loss     : {Mild_weight_loss} Kcal 89%")
        print(f"Weight loss          : {Weight_loss} Kcal 79%")
        print(f"Extreme weight loss  : {Extreme_weight_loss} Kcal 58%")
        print(f'Your Protein Intake : {protein_intake}')
        print(f'Your Fat Intake : {fat_intake}')
        print(f'Your Carbs Intake : {carbs_intake}')

    
    elif goal == 3:
        print("=============Weight Gain Options===========")
        print("=" * 47)
        print(f"Maintenance Calories : {maintenance_cal} kcal 100%")
        print(f"Lean Gain (Lean Bulk) : {weightgain}")
        print(f"Moderate Gain (Moderate Bulk) : {moderate_gain}")
        print(f"Aggressive Gain (Aggressive Bulk) : {aggressive_gain}")
        print(f'Your Protein Intake : {protein_intake}')
        print(f'Your Fat Intake : {fat_intake}')
        print(f'Your Carbs Intake : {carbs_intake}')
    
    elif goal == 1:
        print(f"Your goal is to Maintain your weight : {maintenance_cal}")
        print(f'Your Protein Intake : {protein_intake}')
        print(f'Your Fat Intake : {fat_intake}')
        print(f'Your Carbs Intake : {carbs_intake}')


elif gender == "female":

    cal1 = (10*weight)
    cal2 = (6.25*cm)
    cal3 = (5*age)


    totalcal = (cal1 + cal2 - cal3 -161)

    if choice == 1:
        maintenance_cal = totalcal * 1.2
    elif choice == 2:
        maintenance_cal = totalcal * 1.375
    elif choice == 3:
        maintenance_cal = totalcal * 1.465
    elif choice == 4:
        maintenance_cal = totalcal * 1.55
    elif choice == 5:
        maintenance_cal = totalcal * 1.725
    elif choice == 6:
        maintenance_cal = totalcal * 1.9
    
    maintenance_cal = int(round(maintenance_cal))


    one_gram_protein_cal = 4
    one_gram_carb_cal = 4
    one_gram_fat_cal = 9

    protein_intake = weight * 2
    protein_intake = int(round(protein_intake))

    protein_cal = protein_intake * one_gram_protein_cal
    protein_cal = int(round(protein_cal))

    fat_intake = weight * 0.8
    fat_intake = int(round(fat_intake))

    fat_cal = fat_intake * one_gram_fat_cal
    fat_cal = int(round(fat_cal))

    carbs_cal = maintenance_cal - protein_cal - fat_cal
    carbs_cal = int(round(carbs_cal))

    carbs_intake = carbs_cal / one_gram_carb_cal
    carbs_intake = int(round(carbs_intake))

    Mild_weight_loss = maintenance_cal - 250
    Weight_loss = maintenance_cal - 500
    Mild_weight_loss = maintenance_cal - 250
    Extreme_weight_loss = maintenance_cal - 1000

    weightgain = maintenance_cal + 250
    moderate_gain = maintenance_cal + 500
    aggressive_gain = maintenance_cal + 750

    print("================= Your Result =================")

    if goal == 2:
        print("=============Weight lose Options===========")
        print("=" * 47)
        print(f"Maintenance Calories : {maintenance_cal} kcal 100%")
        print(f"Mild weight loss     : {Mild_weight_loss} Kcal 89%")
        print(f"Weight loss          : {Weight_loss} Kcal 79%")
        print(f"Extreme weight loss  : {Extreme_weight_loss} Kcal 58%")
        print(f'Your Protein Intake : {protein_intake}')
        print(f'Your Fat Intake : {fat_intake}')
        print(f'Your Carbs Intake : {carbs_intake}')
    
    elif goal == 3:
        print("=============Weight Gain Options===========")
        print("=" * 47)
        print(f"Maintenance Calories : {maintenance_cal} kcal 100%")
        print(f"Lean Gain (Lean Bulk) : {weightgain}")
        print(f"Moderate Gain (Moderate Bulk) : {moderate_gain}")
        print(f"Aggressive Gain (Aggressive Bulk) : {aggressive_gain}")
        print(f'Your Protein Intake : {protein_intake}')
        print(f'Your Fat Intake : {fat_intake}')
        print(f'Your Carbs Intake : {carbs_intake}')
    
    elif goal == 1:
        print(f"Your goal is to Maintain your weight : {maintenance_cal}")
        print(f'Your Protein Intake : {protein_intake}')
        print(f'Your Fat Intake : {fat_intake}')
        print(f'Your Carbs Intake : {carbs_intake}')

else:
    print("Please Select Gender")