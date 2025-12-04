

from datetime import datetime

print("=============================================")
print("    Welcome to the Daily Calorie Tracker!    ")
print("=============================================")
print("Track your meals and stay healthy!\n")

meals = []
calories = []

num_meals = int(input("Enter number of meals you want to log today:"))

for i in range(num_meals):
    meal = input(f"Enter meal name {i + 1}: ")
    cal = float(input(f"Enter calories for {meal}: "))
    meals.append(meal)
    calories.append(cal)

total_calories = sum(calories)
average_calories = total_calories / num_meals

daily_limit = float(input("\nEnter your daily calorie limit: "))

if total_calories > daily_limit:
    status = "Exceeded"
    print("\nWARNING: You have exceeded your daily calorie limit!")
else:
    status = "Within Limit"
    print("\nGreat! You are within your daily calorie limit.")

print("\n========== Daily Calorie report ==========")
print("meal name\t\tcalories")
print("------------------------------------------")

for i in range(num_meals):
    print(f"{meals[i]}\t\t{calories[i]}")

print("------------------------------------------")
print(f"Total:\t\t\t{total_calories} calories")
print(f"Average:\t\t{average_calories:.2f}")
print(f"Status:\t\t\t{status}")

save = input("\nDo you want to save this report? (yes/no): ").lower()

if save == 'yes':
    with open("calorie_report.txt", "w") as file:
     file.write("Daily Calorie tracker log\n")
     file.write(f"Date & Time: {datetime.now()}\n\n")

     for i in range(num_meals):
       file.write(f"{meals[i]} - {calories[i]} calories\n")

       file.write(f"\nTotal Calories: {total_calories} \n")
       file.write(f"Average Calories: {average_calories:.2f} \n")
       file.write(f"\nDaily Limit: {daily_limit} \n")
       file.write(f"Status: {status}\n")


       print("\nReport saved successfully as calorie_report.txt")
else:
    print("\nReport not saved.")

print("\nThank you for using the Daily Calorie Tracker. Stay healthy!")