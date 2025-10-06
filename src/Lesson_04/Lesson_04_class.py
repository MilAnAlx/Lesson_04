class Student():
    """Задание 1"""
    def __init__(self,name,age):
        self.name = name
        self._age = age

    def get_info(self):
        return f"Студент {self.name}, возраст {self._age}"
    
    def __str__(self):
        return self.get_info()
    
    def __repr__(self):
        return f"Student(name = '{self.name}', age = '{self._age}')"
    
class GraduateStudent(Student):
    """Задание 2"""
    def __init__(self,name,age,topic):
        super().__init__(name, age)
        self._research_topic = topic
        self.__publications = 0

    def get_info(self):
        return super().get_info() + f", тема: {self._research_topic}"

    def add_publication(self):
        self.__publications += 1

    def __len__(self):
        return self.__publications

    def __str__(self):
        return self.get_info()
    
    def __repr__(self):
        return f"Student(name = '{self.name}', age = '{self._age}, topic = '{self._research_topic}')"

class StudentManager():
    def __init__(self):
        self.__students = []

    def add_student(self, student):
        self.__students.append(student)
    
    def print_all_info(self):
        for obj in self.__students:
            print(obj.get_info())

    def __len__(self):
        return len(self.__students)
    
    def __getitem__(self, idx):
        return self.__students[idx]
    


#Задание 1
print("-----Задание 1-----")
student1 = Student("Анна", 25)
print(student1.get_info())
print(repr(student1))


#Задание 2
print("-----Задание 2-----")
grad_student = GraduateStudent("Петр", 25, "Искусственный интеллект")
print(grad_student.get_info())

grad_student.add_publication()
grad_student.add_publication()
print(f"Количество публикаций: {len(grad_student)}")
print(repr(grad_student))


#Задание 3
print("-----Задание 3-----")
manager = StudentManager()

student1 = Student("Анна", 20)
student2 = GraduateStudent("Петр", 25, "AI")

manager.add_student(student1)
manager.add_student(student2)

print(len(manager))
print(manager[0])

manager.print_all_info()
