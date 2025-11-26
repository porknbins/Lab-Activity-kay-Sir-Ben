import pickle
import os

# Task 4.1: Student Records File System 

def student_records_demo_compact():
    """Demonstrates file I/O operations for student records concisely."""
    print("--- Task 4.1: Student Records File System ---")
    data = {
        201: {'name': 'Dana', 'grade': 'A', 'major': 'Bio'},
        202: {'name': 'Eve', 'grade': 'C+', 'major': 'Hist'},
        203: {'name': 'Frank', 'grade': 'B', 'major': 'Chem'}
    }
    pkl_file, txt_file = 'students.pkl', 'students.txt'

    # Inline file operations using helper functions within the scope
    def rw_file(filename, mode, data=None):
        try:
            with open(filename, mode) as f:
                if 'w' in mode or 'a' in mode:
                    pickle.dump(data, f) if 'b' in mode else f.write(data)
                    print(f"Successfully wrote to {filename} in '{mode}' mode.")
                elif 'r' in mode:
                    return pickle.load(f) if 'b' in mode else f.read()
        except (IOError, pickle.UnpicklingError, FileNotFoundError) as e:
            print(f"Error with file {filename} in '{mode}' mode: {e}")
            return None

    # Save and load pickle
    rw_file(pkl_file, 'wb', data)
    loaded_data = rw_file(pkl_file, 'rb')
    if loaded_data:
        print(f"\nData loaded from pickle: {loaded_data}")

        # Export to text using list comprehension for cleaner writing
        text_content = "\n".join(
            f"ID: {sid}\n  Name: {info['name']}, Grade: {info['grade']}, Major: {info['major']}" 
            for sid, info in loaded_data.items()
        )
        rw_file(txt_file, 'w', "--- Student Records ---\n" + text_content)

# Task 4.2: File Operations Practice 

def file_operations_demo_compact():
    """Demonstrates writing, reading, and appending to a file concisely."""
    print("\n--- Task 4.2: File Operations Practice ---")
    filename = "practice.txt"

    # Define a simplified file helper for text mode
    def text_io(filename, mode, content=""):
        try:
            with open(filename, mode) as f:
                if mode in ('w', 'a'):
                    f.write(content)
                    print(f"Wrote/appended content in '{mode}' mode.")
                elif mode == 'r':
                    return f.read()
        except IOError as e:
            print(f"Error with file {filename}: {e}")
            return None

    # Operations: Write, Read, Append, Read again
    text_io(filename, 'w', "Line 1.\nLine 2.\n")
    print(f"\nContent ('r' mode):\n---\n{text_io(filename, 'r').strip()}\n---")
    text_io(filename, 'a', "Line 3 (appended).\n")
    print(f"\nFinal Content ('r' mode):\n---\n{text_io(filename, 'r').strip()}\n---")

# Main execution block
if __name__ == "__main__":
    student_records_demo_compact()
    file_operations_demo_compact()
    # Clean up generated files
    for f in ['students.pkl', 'students.txt', 'practice.txt']:
        if os.path.exists(f): os.remove(f)
