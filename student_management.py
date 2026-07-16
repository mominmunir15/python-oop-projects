class Student:
  def __init__(self, name, age, roll_no):
        self.name = name
        self.age = age
        self.roll_no = roll_no

  def display(self):
        print("Name:", self.name, "Age:", self.age, "Roll No:", self.roll_no)

       

class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self,student):
        for s in self.students:
            self.students.append(student)
            print("Student added successfully.")
            if s.roll_no == student.roll_no:
                print( s.roll_no, "Student with this roll number already exists.")
                return
    
        
        self.students.append(student)

    def display(self):
        if not self.students:
            print("No students found.")
            return
        
        for student in self.students:
            student.display()            
    
    def delete_student(self,roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                self.students.remove(student)
                print("Student with roll number", roll_no, "has been deleted.")
                return
        print("Student with roll number", roll_no, "not found.")

    def search_student(self,roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                return student
    
    def update_student(self,roll_no, name = None, age = None):
        for student in self.students:
            if student.roll_no == roll_no:
                if name is not None:
                    student.name = name
                if age is not None:
                    student.age = age
                print("Student with roll number", roll_no, "has been updated.")
                return
        print("Student with roll number", roll_no, "not found.")


        

manager = StudentManager()

s1 = Student("Ali", 20, 101)
s2 = Student("Waleed", 26, 102)
s3 = Student("Momin", 21, 103)

manager.add_student(s1)
manager.add_student(s2)
manager.add_student(s3)


manager.display()

print("Updating...")

manager.update_student(101, name = "Ahmad")
manager.update_student(102, age = 22)
manager.update_student(105, name = "Zeeshan")

print("Deleting student with roll number 103...")
manager.delete_student(103)
manager.delete_student(105)



manager.display()




student = manager.search_student(110)

if student:
    print("\nStudent Found:")
    student.display()
else:
    print("Student not found.")


