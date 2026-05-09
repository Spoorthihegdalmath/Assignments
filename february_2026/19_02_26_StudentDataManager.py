# Date: 19-02-2026
# Assignment Name: Student Data Manager

class StudentDataManager:
    def __init__(self):
        # Step 1: Initialize an empty dictionary to hold student records
        self.students = {}
        
    def add_student(self, name, age, grades):
        """Adds a new student to the records"""
        # Step 2: Store student details
        self.students[name] = {"age": age, "grades": grades}
        print(f"Added student: {name}")
        
    def calculate_average(self, name):
        """Calculates the average grade of a given student"""
        # Step 3: Compute average from the grades list
        if name in self.students:
            grades = self.students[name]["grades"]
            if grades:
                avg = sum(grades) / len(grades)
                return avg
            return 0.0
        return None
        
    def display_all(self):
        """Displays all students and their data"""
        # Step 4: Formatting output
        print("\n--- Current Student Records ---")
        for name, details in self.students.items():
            avg = self.calculate_average(name)
            print(f"Name: {name} | Age: {details['age']} | Avg Grade: {avg:.2f}")

if __name__ == "__main__":
    # Step 5: Test the Manager functionalities
    manager = StudentDataManager()
    manager.add_student("Alice", 20, [85, 90, 88])
    manager.add_student("Bob", 22, [78, 81, 74])
    manager.add_student("Charlie", 19, [95, 99, 92])
    
    manager.display_all()
