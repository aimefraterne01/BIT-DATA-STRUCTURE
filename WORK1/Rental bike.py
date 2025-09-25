# ---------------------------------------------
# 1. Integers: Generate values and compute stats
# ---------------------------------------------
bike_rentals = [12, 18, 25, 10, 30, 22]  # integers representing bikes rented per day

total_rentals = sum(bike_rentals)
average_rentals = total_rentals / len(bike_rentals)
min_rentals = min(bike_rentals)
max_rentals = max(bike_rentals)

# ---------------------------------------------
# 2. Strings: Formatted report with f-strings
# ---------------------------------------------
report = (
    f"Total Bike Rentals: {total_rentals}\n"
    f"Average Bike Rentals: {average_rentals:.2f}\n"
    f"Minimum Rentals in a day: {min_rentals}\n"
    f"Maximum Rentals in a day: {max_rentals}"
)

print("---- Bike Rental Report (Integer) ----")
print(report)

# ---------------------------------------------
# 3. Booleans: Apply threshold condition
# ---------------------------------------------

print("\n---- Status Check (formated String) ----")
threshold = 20
# compound condition: average must exceed threshold and max must also be above 25
if (average_rentals > threshold) and (max_rentals > 25):
    print("Status: Above Standard 🚴")
else:
    print("Status: Below Standard ⚠️")

# ---------------------------------------------
# 4. Lists: Maintain and modify rental records
# ---------------------------------------------

print("\n---- Rental Days List Operations (Adding and removing and sorting) ----")
rental_list = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
print("\nList before modifications:", rental_list)

# Add new element
rental_list.append("Saturday")

# Remove element based on condition (if "Tuesday" exists)
if "Tuesday" in rental_list:
    rental_list.remove("Tuesday")

# Sort the list
rental_list.sort()
print("List after modifications:", rental_list)

# ---------------------------------------------
# 5. Arrays: Using Python's array module
# ---------------------------------------------

print("\n---- Array Operations (Sum and Comparison) ----")
import array

rental_array = array.array("i", [12, 18, 25, 10, 30])  # integer array
array_sum = sum(rental_array)

print("\nArray sum:", array_sum)
print("List sum:", sum(bike_rentals))

if array_sum == sum(bike_rentals):
    print("Array and List totals match ✅")
else:
    print("Array and List totals differ ❌")

# ---------------------------------------------
# 6. Dictionaries: List of dictionaries
# ---------------------------------------------

print("\n---- Dictionary Operations (Update, Delete, Total) ----")
rental_records = [
    {"id": 1, "name": "Alice", "value": 12},
    {"id": 2, "name": "Bob", "value": 18},
    {"id": 3, "name": "Charlie", "value": 25},
]

# Update one record (Bob's rentals)
print("\n The records before update : ", rental_records)
rental_records[1]["value"] = 20


print("\n The records after  update and before delete : ", rental_records)
# Delete another record (Charlie)
rental_records = [rec for rec in rental_records if rec["id"] != 3]


# Compute total of 'value' field
total_value = sum(rec["value"] for rec in rental_records)

print("\nUpdated Records after delete:", rental_records)
print("Total value of rentals in records:", total_value)
