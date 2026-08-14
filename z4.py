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
    def graduate(self,student,course,grades):
        if isinstance(student,Student) and 10 >= grades > 0:
            if course in student.hw_grades.keys():
                student.hw_grades[course] += [grades]
            else:
                student.hw_grades.setdefault(course, []).append(grades)
    def __str__(self):
        return f'Имя: {self.name} \nФамилия: {self.surname}\n'

class Student:
    def __init__(self,name,surname,gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.courses_in_progress = []
        self.courses_finished = []
        self.hw_grades = {}
    def rate_lecture(self,lect, course, grades):
        if isinstance(lect, Lecturer) and course in lect.courses_attached:
            if course in lect.courses_attached:
                if course in lect.grades.keys():
                    lect.grades[course] += [grades]
                else:
                    lect.grades.setdefault(course, []).append(grades)
        else:
            return 'Ошибка'
    def __str__(self):
        av_grad =sum(self.hw_grades.values())/len(self.hw_grades.values())
        return f'Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания:{av_grad}\nКурсы \
в процессе изучения: {self.courses_in_progress}\nЗавершенные курсы: {self.courses_finished}\n'
    def __gt__(self,other):
        return sum(self.hw_grades) > sum(other.hw_grades)

def average_grade(lst,course):
    total = 0
    count = 0
    for st in lst:
        if course in st.hw_grades.keys():
            total += sum(st.hw_grades[course])
            count += len(st.hw_grades[course])
    if count > 0:
        return total/count
    else:
        return "Оценок ДЗ по этому курсу нет"

def average_lector_grade(lst,course):
    total = 0
    count = 0
    for lec in lst:
        if course in lec.grades.keys():
            total += sum(lec.grades[course])
            count += len(lec.grades[course])
    if count > 0:
        return total/count
    else:
        return "Оценок лектора по этому курсу нет"

lecturer_1 = Lecturer('Иван', 'Иванов')
lecturer_2 = Lecturer('Пётр', 'Петров')
reviewer_1 = Reviewer('Николай', 'Николаев')
reviewer_2 = Reviewer('Сергей', 'Сергеев')
student_1 = Student('Алёхина', 'Ольга', 'Ж')
student_2 = Student('Алексей', 'Орлов', 'М')

student_1.courses_in_progress += ['Python', 'Java']
student_2.courses_in_progress += ['Введение в программирование']

lecturer_1.courses_attached += ['Python', 'C++']
lecturer_2.courses_attached += ['Введение в программирование']
reviewer_1.courses_attached += ['Python', 'C++']
reviewer_2.courses_attached += ['Введение в программирование']

student_1.rate_lecture(lecturer_1, 'C++', 7)
student_1.rate_lecture(lecturer_1, 'C++', 10)
student_2.rate_lecture(lecturer_2, 'Введение в программирование', 9)

reviewer_1.graduate(student_1,'Python',9)
reviewer_1.graduate(student_1,'C++',7)
reviewer_1.graduate(student_2,'C++',10)
reviewer_2.graduate(student_2,'Введение в программирование',10)

print(average_lector_grade([lecturer_1,lecturer_2],'Python'))