from functools import wraps

#функция как класс
def Student(name, age):
    def self():
        return None

    def get_name():
        return name 
    
    def set_name(new_name):
        nonlocal name
        name = new_name

    def get_age():
        return age
    
    def set_age(new_age):
        nonlocal age
        age = new_age

    def get_info():
        return f"Студент {name}, возраст {age}"
    
    self.get_name = get_name
    self.set_name = set_name
    self.get_age = get_age
    self.set_age = set_age
    self.get_info = get_info

    return self
    
#наследование
def GraduateStudent(name, age, research_topic):
    self = Student(name, age)
    self._publications = 0
    #self = wraps(self)(self)

    def get_info():
        return f"Студент {name} возраст {age}, тема: {research_topic}"

    def get_topic():
        return research_topic
    
    def set_topic(new_topic):
        nonlocal research_topic
        research_topic = new_topic

    def add_publications():
        self._publications += 1

    def get_publications():
        return self._publications

    self.get_info = get_info
    self.get_topic = get_topic
    self.set_topic = set_topic
    self.add_publications = add_publications
    self.get_publications = get_publications

    return self

def StudentManager():
    #приватный атрибут
    students = {}

    def self():
        return None

    def add_student(student):
        students[len(students)] = student
    
    def print_info():
        for student in students:
            print(students[student].get_info())

    self.add_student = add_student
    self.print_info  = print_info

    return self
    

student = Student("Иван",18)
print(student.get_info())
student.set_age(20)
print(student.get_info())

grad_student = GraduateStudent("Петр", 25, "Искусственный интеллект")
print(grad_student.get_info())

grad_student.add_publications()
grad_student.add_publications()
print(f"Количество публикаций: {grad_student.get_publications()}")

manager = StudentManager()
student1 = Student("Анна", 20)
student2 = GraduateStudent("Петр", 25, "AI")

manager.add_student(student1)
manager.add_student(student2)
#полиморфизм
manager.print_info()

