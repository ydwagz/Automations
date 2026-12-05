class Classes:
    classes = []
    teachers = []
    
    def __init__(self, name="", teacher=None, students=None):
        self.name = name
        self.teacher = teacher
        self.students = students
        if name:
            self.classes.append({"name": self.name, "teacher": self.teacher, "students": self.students})

    def __str__(self):
        return f"{self.name}, taught by: {self.teacher}"

    def add_class(self, name, teacher, students=None):
        if students is None:
            students = []
        if teacher in None:
            teacher = []
        self.classes.append({
            "name": name.lower(),
            "teacher": [t.lower() for t in teacher],
            "students": [s.lower() for s in students]
        })
        print(f"adding class {name} success!")   

    def remove_class(self, name, teacher):
        target_name = name.lower()
        target_teacher = [t.lower() for t in teacher]
        if any(c["name"] == target_name and c["teacher"] == target_teacher for c in self.classes):
            self.classes[:] = [c for c in self.classes
                            if not (c["name"] == target_name and c["teacher"] == target_teacher)]
            print(f"removing class {name} success!")
        else:
            raise TeacherOrStudentNotInList("Teacher or class was not found")   

    def print_classes(self):
        for class_ in self.classes:
            print(class_["name"])
        print("-----------")


class Student:
    students = []

    def __init__(self, name="", age=0, grade=0, class_id=0):
        self.name = name
        self.age = int(age)
        self.grade = int(grade)
        self.class_id = int(class_id)
        if name:
            self.students.append({"name": self.name, "age": self.age, "grade": self.grade, "class_id": self.class_id})

    def __str__(self):
        return f"{self.name}, Age: {self.age}, Grade: {self.grade}"

    def add_student(self, name, age, grade, class_id):
            if age < 0:
                raise NegativeAgeError("Age can not be negative.")
            elif grade < 0:
                raise NegativeGradeError("Grade can not be negative")
            elif class_id < 0:
                raise InvalidClassIDError("Wrong class id")
            else:
                self.students.append({"name": name.lower(), "age": int(age), "grade": int(grade), "class_id": int(class_id)})
                print(f"adding student {name} success!")

    def remove_student(self, name, age, grade, class_id):
            target = {"name": name.lower(), "age": int(age), "grade": int(grade), "class_id": int(class_id)}
            if target in self.students:
                self.students[:] = [s for s in self.students if s != target]
                print(f"removing student {name} success!")
            else:
                raise TeacherOrStudentNotInList("Teacher or student is not in the list")
            
    def print_students(self):
        for student in self.students:
            print(student["name"])
        print("------------")


class Teacher:
    teachers = []

    def __init__(self, name="", subject="", classes=[]):
        self.name = name
        self.subject = subject
        self.classes = classes
        if name:
            self.teachers.append({"name": self.name, "subject": self.subject, "classes": self.classes})

    def __str__(self):
        return f"{self.name}, teaches: {self.subject}, in {self.classes}"

    def add_teacher(self, name, subject, classes):
        try:
            self.teachers.append({"name": name.lower(), "subject": subject.lower(), "classes": [c.lower() for c in classes]})
            print(f"adding teacher {name} success!")
        except:
            check_errors()

    def remove_teacher(self, name, subject, teaching_subjects):
        target = {"name": name.lower(), "subject": subject.lower(), "classes": [c.lower() for c in teaching_subjects]}
        if target in self.teachers:
            self.teachers[:] = [t for t in self.teachers if t != target]
            print(f"removing teacher {name} success!")

        else:
            raise TeacherOrStudentNotInList("Teacher or student is not in the list")

    def print_teachers(self):
        for teacher in self.teachers:
            print(teacher["name"])
        print("-----------")


def check_errors():
    if ValueError:
        print("Value Error: Please check your input values.")
    elif TypeError:
        print("Type Error: Please check your input types.")
    elif IndexError:
        print("Index Error: Please check your input indices.")
    else:
        print("An unexpected error occurred. Please try again.")


class NegativeAgeError(Exception):
    pass

class NegativeGradeError(Exception):
   pass

class InvalidClassIDError(Exception):
    pass

class TeacherOrStudentNotInList(Exception):
    pass






student1 = Student()
teacher1 = Teacher()
class1 = Classes()

 
student1.add_student("Luca Godadze", 15, 9, 1234)
student1.add_student("Nia Godadze", 10, 5, 89781)
teacher1.add_teacher("Merab Kankalashvili", "Biology", ["201"])
teacher1.add_teacher("Ana Nozadze", "Computer Science", ["1234"])

    


class1.add_class("Biology", ["Merab Kankalashvili"], ["Luca Godadze", "Nia Godadze"])
class1.add_class("Computer Science", ["Ana Nozadze"], ["Luca Godadze"])


try:
    student1.remove_student("nobody", 1, 1, 1)
except TeacherOrStudentNotInList as e:
    print(e)


student1.print_students()
teacher1.print_teachers()
class1.print_classes()

try:
    student1.remove_student("Nia Godadze", 10, 5, 89781)
except TeacherOrStudentNotInList as e:
    print(e)

student1.print_students()
try:
    class1.remove_class("Biology", ["Merab Kankalashvili"])
except TeacherOrStudentNotInList as e:
    print(e)

class1.print_classes()


