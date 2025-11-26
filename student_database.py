import re
from collections import Counter

# Task 3.1: Student Database 

def student_database_demo_compact():
    """Demonstrates a dictionary-based student database concisely."""
    print("--- Task 3.1: Student Database ---")
    # Initialize database with initial students using a dictionary comprehension
    students_db = {
        101: {'name': 'Paul', 'grade': 'A', 'major': 'CS'},
        102: {'name': 'Carl', 'grade': 'B', 'major': 'IT'},
        103: {'name': 'Jen', 'grade': 'A-', 'major': 'DS'}
    }
    
    print("Initial students:", students_db)

    # Function to add/update student info inline
    def manage_student(db, sid, name=None, grade=None, major=None):
        if sid not in db and name and grade and major:
            db[sid] = {'name': name, 'grade': grade, 'major': major}
            print(f"Added student {name} ({sid}).")
        elif sid in db and grade:
            db[sid]['grade'] = grade
            print(f"Updated grade for {sid} to '{grade}'.")
        else:
            print(f"Info for {sid}: {db.get(sid, 'Not found')}")

    # Operations
    manage_student(students_db, 104, 'David', 'B+', 'Physics')
    manage_student(students_db, 102) # Get info
    manage_student(students_db, 102, grade='B+') # Update grade

    print("\n--- Final Student Database ---")
    for sid, info in students_db.items():
        print(f"ID {sid}: {info}")

# Task 3.2: Word Frequency Counter 

def word_frequency_counter_demo_compact():
    """Counts and displays the frequency of each word in a text concisely."""
    print("\n--- Task 3.2: Word Frequency Counter ---")
    sample_text = "His palms are sweaty, knees weak, arms are heavy There's vomit on his sweater already, mom's spaghetti"
    print(f"Original Text: \"{sample_text}\"")

    # Use Counter directly on the cleaned, split words
    words = re.sub(r'[^\w\s]', '', sample_text).lower().split()
    frequency_map = Counter(words)

    print("\nWord Frequencies (sorted by count descending):")
    # Iterate over most common items
    for word, count in frequency_map.most_common():
        print(f"'{word}': {count}")
    
    # Identify the most common word
    if frequency_map:
        most_common_word, count = frequency_map.most_common(1)[0]
        print(f"\nMost common word: '{most_common_word}' (appeared {count} times)")

# Main execution block
if __name__ == "__main__":
    student_database_demo_compact()
    word_frequency_counter_demo_compact()
