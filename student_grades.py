import math

# Task 1.1: Student Grade Manager 

def student_grade_manager_demo_compact():
    """Demonstrates student grade management using lists concisely."""
    print("--- Task 1.1: Student Grade Manager  ---")
    # Initialize data using a list of tuples for cleaner association
    students = [("Alice", 85), ("Bob", 92), ("Charlie", 78)]
    print(f"Initial students: {students}")

    # Use a lambda for average calculation
    calc_avg = lambda s_list: sum(g for _, g in s_list) / len(s_list) if s_list else 0.0

    # Inline operations
    average = calc_avg(students)
    highest = max(g for _, g in students) if students else None
    
    # Display results using list comprehension in print
    print("\nStudent Grades:")
    [print(f"{name}: {grade}") for name, grade in students]
    print(f"Average Grade: {average:.1f}")
    print(f"Highest Grade: {highest}")


# Task 1.2: List Operations Practice 

def list_operations_demo_compact():
    """Demonstrates various fundamental list operations concisely."""
    print("\n--- Task 1.2: List Operations Practice ---")
    numbers = [5, 2, 8, 1, 9, 3]
    print(f"Original list: {numbers}")

    # Perform and print all operations inline
    print(f"Sorted list: {sorted(numbers)}")
    print(f"Sum of elements: {sum(numbers)}")
    print(f"Average of elements: {sum(numbers) / len(numbers) if numbers else 0:.2f}")
    print(f"Maximum value: {max(numbers)}")
    print(f"Minimum value: {min(numbers)}")
    print(f"Length of the list: {len(numbers)}")


# Main execution block
if __name__ == "__main__":
    student_grade_manager_demo_compact()
    list_operations_demo_compact()
