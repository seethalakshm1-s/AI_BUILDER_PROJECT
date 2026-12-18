
import json
import os

# Weekly available study hours
free_hours = {
    "Mon": 1,
    "Tue": 0,
    "Wed": 2,
    "Thu": 1,
    "Fri": 0,
    "Sat": 3
}

# Total study hours required
study_goal = 6

# Create an empty study plan
plan = {}
remaining = study_goal

print("WEEKLY STUDY PLANNER")
print("--------------------")

# Allocate study hours
for day, hours in free_hours.items():

    planned = min(hours, remaining)

    plan[day] = planned

    remaining -= planned

    print(
        f"{day}: free {hours} h, "
        f"planned {planned} h, "
        f"still needed {remaining} h"
    )

# Display final plan
print("\nPlan:", plan)

# Check whether the goal is achieved
if remaining == 0:
    print("Check: goal met")
else:
    print("Check: goal not met")
    print("Additional hours needed:", remaining)

# Ask user whether to save
choice = input("\nSave this plan? (yes/no): ").strip().lower()

if choice == "yes":

    with open("study_plan.json", "w") as file:
        json.dump(plan, file, indent=4)

    print("Plan saved successfully!")

elif choice == "no":

    print("Plan was not saved.")

else:

    print("Invalid choice. Please enter yes or no.")
