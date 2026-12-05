students = []
teachers = []
classes  = []



class Classes:
    def __init__(self, name="", teacher=[], students=[]):
        self.name = name
        self.teacher = teacher
        self.students = students
        if name:
            classes.append({ "name": self.name, "teacher": self.teacher, "students": self.students})

    def __str__(self):
        return f"{self.name}, taught by: {self.teacher}"

    def add_class(self, name, teacher, students=[]):
        try:
            classes.append({"name": name.lower(), "teacher": [t.lower() for t in teacher], "students": [s.lower() for s in students]})
            print(f"adding class {name} success!")
        except:
            print("something went wrong, please try again")

    def remove_class(self, name, teacher):
        try:
            target = {"name": name.lower(), "teacher": [t.lower() for t in teacher]}
            classes[:] = [c for c in classes if c != target]
            print(f"removing class {name} success!")
        except:
            print("something went wrong, please try again")

    def print_classes(self):
        for class_ in classes:
            print(class_["name"])
        print("-----------")


class Student(Classes):
    def __init__(self, name="", age=0, grade=0, class_id=0):
        super().__init__(name=name, teacher=[])
        self.age = int(age)
        self.grade = int(grade)
        self.class_id = int(class_id)
        if name:
            students.append({"name": self.name, "age": self.age, "grade": self.grade, "class_id": self.class_id})

    def __str__(self):
        return f"{self.name}, Age: {self.age}, Grade: {self.grade}"


    def add_student(self, name, age, grade, class_id):
        try:
            students.append({"name": name.lower(), "age": int(age), "grade": int(grade), "class_id": int(class_id)})
            print(f"adding student {name} success!")
        except:
            print("Something went wrong please try again.")

    def remove_student(self, name, age, grade, class_id):
        try:
            target = {"name": name.lower(), "age": int(age), "grade": int(grade), "class_id": int(class_id)}
            students[:] = [s for s in students if s != target]
            print(f"removing student {name} success!")
        except:
            print("something went wrong, please try again.")   

    def print_students(self):
        for student in students:
            print(student["name"])
        print("------------")


class Teacher(Classes):
    def __init__(self, name="", subject="", classes=0):
        self.name = name
        self.subject = subject
        self.classes = classes
        if name:
            teachers.append({"name": self.name, "subject": self.subject, "classes": self.classes})

    def __str__(self):
        return f"{self.name}, teaches: {self.subject}, in {self.classes}"

    def add_teacher(self, name, subject, classes):
        try:
            teachers.append({"name": name.lower(), "subject": subject.lower(), "classes": [c.lower() for c in classes]})
            print(f"adding teacher {name} success!")
        except:
            print("something went wrong, please try again")

    def remove_teacher(self, name, subject, classes):
        try:
            target = {"name": name.lower(), "subject": subject.lower(), "classes": [c.lower() for c in classes]}
            teachers[:] = [t for t in teachers if t != target]
            print(f"removing teacher {name} success!")
        except:
            print("something went wrong, please try again")   

    def print_teachers(self):
        for teacher in teachers:
            print(teacher["name"])
        print("-----------") 

student1 = Student()
teacher1 = Teacher()
class1 = Classes()

student1.add_student("Luca Godadze", 15, 9, 1234)
student1.add_student("Nia Godadze", 10, 5, 89781)
teacher1.add_teacher("Merab kankalashvili", "Biology", ["201"])
teacher1.add_teacher("ana nozadze", "computer sciance", ["1234"])

class1.add_class("Biology", ["Merab kankalashvili"], ["Luca Godadze", "Nia Godadze"])
class1.add_class("computer sciance", ["ana nozadze"], ["Luca Godadze"])


student1.print_students()
teacher1.print_teachers()
class1.print_classes()

student1.remove_student("Nia Godadze", 10, 5, 89781)

class1.print_classes()
student1.print_students()