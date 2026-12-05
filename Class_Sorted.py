import random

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
    
    def assign_classes(self, teacher=None, students=None, name=None, class_id=None):
        if class_id is None:
            class_id = random.randint(1, 10000)

        chunk_size = max(1, len(students) // len(teacher)) if isinstance(teacher, list) else len(students)

        if isinstance(teacher, list):
            for i, t in enumerate(teacher):
                start = i * chunk_size
                end = start + chunk_size if i < len(teacher) - 1 else len(students)
                chunk = [s["name"] for s in students[start:end]]
                cid = class_id + i
                self.classes.append({
                    "name": name or f"Class {cid}",
                    "teacher": [t.lower()],
                    "students": chunk,
                    "class_id": cid
                })
                print(f"assigned '{name or f'Class {cid}'}' (id={cid}) to {t}: {len(chunk)} students")
        else:
            self.classes.append({
                "name": name or f"Class {class_id}",
                "teacher": [teacher.lower()] if teacher else [],
                "students": [s["name"] for s in students],
                "class_id": class_id
            })
            print(f"assigned '{name or f'Class {class_id}'}' (id={class_id}) to {teacher}: {len(students)} students")     
            
        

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

 
# --- Teachers (10) ---
teacher1.add_teacher("Merab Kankalashvili", "Biology", ["201"])
teacher1.add_teacher("Ana Nozadze", "Computer Science", ["1234"])
teacher1.add_teacher("Giorgi Beridze", "Mathematics", ["305"])
teacher1.add_teacher("Nino Chkheidze", "History", ["412"])
teacher1.add_teacher("Levan Tsiklauri", "Physics", ["208"])
teacher1.add_teacher("Tamar Kapanadze", "Literature", ["501"])
teacher1.add_teacher("Davit Javakhishvili", "Chemistry", ["317"])
teacher1.add_teacher("Mariam Lomidze", "English", ["604"])
teacher1.add_teacher("Saba Khidasheli", "Geography", ["420"])
teacher1.add_teacher("Ketevan Amiranashvili", "Art", ["703"])

# --- Students (50) ---
student1.add_student("Luca Godadze", 15, 9, 1234)
student1.add_student("Nia Godadze", 10, 5, 89781)
student1.add_student("Giorgi Beridze", 14, 8, 305)
student1.add_student("Nino Chkheidze", 16, 10, 412)
student1.add_student("Levan Tsiklauri", 13, 7, 208)
student1.add_student("Tamar Kapanadze", 17, 11, 501)
student1.add_student("Davit Javakhishvili", 12, 6, 317)
student1.add_student("Mariam Lomidze", 15, 9, 604)
student1.add_student("Saba Khidasheli", 14, 8, 420)
student1.add_student("Ketevan Amiranashvili", 11, 5, 703)
student1.add_student("Luka Gorgiladze", 16, 10, 201)
student1.add_student("Ana Beridze", 13, 7, 305)
student1.add_student("Nika Chkheidze", 15, 9, 1234)
student1.add_student("Sofia Tsiklauri", 12, 6, 208)
student1.add_student("Oto Kapanadze", 17, 11, 501)
student1.add_student("Eka Javakhishvili", 14, 8, 317)
student1.add_student("Rusudan Lomidze", 10, 4, 604)
student1.add_student("Ia Khidasheli", 16, 10, 420)
student1.add_student("Giga Amiranashvili", 13, 7, 703)
student1.add_student("Lado Godadze", 15, 9, 201)
student1.add_student("Beka Beridze", 11, 5, 305)
student1.add_student("Tornike Chkheidze", 14, 8, 1234)
student1.add_student("Manana Tsiklauri", 16, 10, 208)
student1.add_student("Zura Kapanadze", 12, 6, 501)
student1.add_student("Nana Javakhishvili", 17, 11, 317)
student1.add_student("Zura Lomidze", 13, 7, 604)
student1.add_student("Misha Khidasheli", 15, 9, 420)
student1.add_student("Kato Amiranashvili", 14, 8, 703)
student1.add_student("Lezo Godadze", 10, 4, 201)
student1.add_student("Vano Beridze", 16, 10, 305)
student1.add_student("Soso Chkheidze", 12, 6, 1234)
student1.add_student("Temo Tsiklauri", 15, 9, 208)
student1.add_student("Nino Kapanadze", 13, 7, 501)
student1.add_student("Giya Javakhishvili", 17, 11, 317)
student1.add_student("Ola Lomidze", 14, 8, 604)
student1.add_student("Bachi Khidasheli", 11, 5, 420)
student1.add_student("Nuka Amiranashvili", 16, 10, 703)
student1.add_student("Zaza Godadze", 13, 7, 201)
student1.add_student("Lela Beridze", 15, 9, 305)
student1.add_student("Kobe Chkheidze", 12, 6, 1234)
student1.add_student("Aliko Tsiklauri", 14, 8, 208)
student1.add_student("Gela Kapanadze", 10, 4, 501)
student1.add_student("Mato Javakhishvili", 16, 10, 317)
student1.add_student("Saba Lomidze", 17, 11, 604)
student1.add_student("Ira Khidasheli", 13, 7, 420)
student1.add_student("Phebe Amiranashvili", 15, 9, 703)
student1.add_student("Nino Godadze", 14, 8, 201)
student1.add_student("Luka Beridze", 11, 5, 305)
student1.add_student("Ana Chkheidze", 12, 6, 1234)
student1.add_student("Giorgi Tsiklauri", 16, 10, 208)

class1.assign_classes(
    teacher=[t["name"] for t in teacher1.teachers],
    students=student1.students,
    name="General",
    class_id=1
)   