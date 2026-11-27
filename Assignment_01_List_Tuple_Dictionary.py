# Assignment 1: Different Operations on List, Tuple and Dictionary
# Student data structures: Add, Delete and Update operations

print("===== LIST OPERATIONS =====")

students_list = ["Aarav", "Riya", "Kabir", "Sneha"]
print("Original List:", students_list)

# Add
students_list.append("Ananya")
print("After Adding Ananya:", students_list)

# Update
students_list[1] = "Priya"
print("After Updating Riya to Priya:", students_list)

# Delete
students_list.remove("Kabir")
print("After Deleting Kabir:", students_list)

# Additional list methods
students_list.sort()
print("Sorted List:", students_list)
print("Number of students:", len(students_list))


print("\n===== TUPLE OPERATIONS =====")

students_tuple = ("Aarav", "Riya", "Kabir", "Sneha")
print("Original Tuple:", students_tuple)

# Tuples are immutable, so convert to a list to add, update, or delete
students_temp = list(students_tuple)

# Add
students_temp.append("Ananya")
print("After Adding Ananya:", students_temp)

# Update
students_temp[1] = "Priya"
print("After Updating Riya to Priya:", students_temp)

# Delete
students_temp.remove("Kabir")
print("After Deleting Kabir:", students_temp)

# Convert back to tuple
students_tuple = tuple(students_temp)
print("Final Tuple:", students_tuple)

# Additional tuple methods
print("Count of Aarav:", students_tuple.count("Aarav"))
print("Index of Sneha:", students_tuple.index("Sneha"))


print("\n===== DICTIONARY OPERATIONS =====")

students_dict = {
    101: "Aarav",
    102: "Riya",
    103: "Kabir",
    104: "Sneha"
}
print("Original Dictionary:", students_dict)

# Add
students_dict[105] = "Ananya"
print("After Adding Student 105:", students_dict)

# Update
students_dict[102] = "Priya"
print("After Updating Student 102:", students_dict)

# Delete
del students_dict[103]
print("After Deleting Student 103:", students_dict)

# Additional dictionary methods
print("Student IDs:", students_dict.keys())
print("Student Names:", students_dict.values())
print("Student Records:", students_dict.items())
print("Total Students:", len(students_dict))


print("\n===== PROGRAM COMPLETED =====")
