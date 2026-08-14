class Mentor:
    def __init__(self,name,surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self,name,surname):
        super().__init__(name,surname)
        self.grades = {}
    def __str__(self):
        av_grad =sum(self.grades.values())/len(self.grades)
        return f'Имя: {self.name}\nФамилия: {self.surname}\nКурсы: {self.courses_attached}\nСредняя оценка за лекции:{av_grad}\n\n'
    def __gt__(self,other):
        return sum(self.grades.values()) > sum(other.grades.values())

class Reviewer(Mentor):
    def __init__(self,name,surname):
        super().__init__(name,surname)
    def graduate(self,student,grades):
        if isinstance(student,Student) and 10 >= grades > 0:
            student.hw_grades += [grades]
    def __str__(self):
        return f'Имя: {self.name} \nФамилия: {self.surname}\n'

class Student:
    def __init__(self,name,surname,gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.courses_in_progress = []
        self.courses_finished = []
        self.hw_grades = []
    def rate_lecture(self,lect, cour, grades):
        if isinstance(lect, Lecturer) and cour in lect.courses_attached:
            lect.grades[cour] = grades
        else:
            return 'Ошибка'
    def __str__(self):
        av_grad =sum(self.hw_grades)/len(self.hw_grades)
        return f'Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания:{av_grad}\nКурсы \
в процессе изучения: {self.courses_in_progress}\nЗавершенные курсы: {self.courses_finished}\n'
    def __gt__(self,other):
        return sum(self.hw_grades) > sum(other.hw_grades)

lecturer_1 = Lecturer('Иван', 'Иванов')
lecturer_2 = Lecturer('Пётр', 'Петров')
reviewer = Reviewer('Николай', 'Николаев')
student = Student('Алёхина', 'Ольга', 'Ж')
student_1 = Student('Алексей', 'Орлов', 'М')

student.courses_in_progress += ['Python', 'Java']
student.courses_in_progress += ['Введение в программирование']
lecturer_1.courses_attached += ['Python', 'C++']
lecturer_2.courses_attached += ['Введение в программирование']
reviewer.courses_attached += ['Python', 'C++']

student.rate_lecture(lecturer_1, 'Python', 7)
student.rate_lecture(lecturer_2, 'Введение в программирование', 9)

reviewer.graduate(student,9)
reviewer.graduate(student_1,10)

print(student_1 > student)
#print(lecturer_1 > lecturer_2)

