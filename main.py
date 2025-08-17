class Student:

    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
        self.avr_grade = 0

    def __str__(self):
        return (
            f"Имя:{self.name}\nФамилия:{self.surname}\nСредняя оценка за домашние задания:{self.avr_grades()}\n"
            f"Курсы в процессе изучения:{self.courses_in_progress}\nЗавершенные курсы:{self.finished_courses}"
        )

    def rate_lecture(self, lecturer, course, grade):
        if (
            isinstance(lecturer, Lecturer)
            and course in lecturer.courses_attached
            and course in self.courses_in_progress
        ):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return "Ошибка"

    def avr_grades(self):
        list_grades = list(self.grades.values())
        all_grades = [grade for sublist in list_grades for grade in sublist]
        if not all_grades:
            return 0
        self.avr_grade = sum(all_grades) / len(all_grades)
        return self.avr_grade

    def __lt__(self, other):
        if isinstance(other, Student):
            return self.avr_grades() < other.avr_grades()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.avr_grades() > other.avr_grades()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.avr_grades() == other.avr_grades()
        return NotImplemented


class Mentor:

    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):

    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}
        self.avr_grade = 0

    def __str__(self):
        return f"Имя:{self.name}\nФамилия:{self.surname}\nСредняя оценка за лекции:{self.avr_grades()}"

    def avr_grades(self):
        list_grades = list(self.grades.values())
        all_grades = [grade for sublist in list_grades for grade in sublist]
        if not all_grades:
            return 0
        self.avr_grade = sum(all_grades) / len(all_grades)
        return self.avr_grade

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.avr_grades() < other.avr_grades()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.avr_grades() > other.avr_grades()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.avr_grades() == other.avr_grades()
        return NotImplemented


class Reviewer(Mentor):

    def __init__(self, name, surname):
        super().__init__(name, surname)

    def __str__(self):
        return f"Имя:{self.name}\nФамилия:{self.surname}"

    def rate_student(self, student, course, grade):
        if (
            isinstance(student, Student)
            and course in self.courses_attached
            and course in student.courses_in_progress
        ):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return "Ошибка"


mentor_one = Mentor("Иван", "Иванов")
mentor_two = Mentor("Петр", "Петров")

lecturer_one = Lecturer("Василий", "Васильев")
lecturer_two = Lecturer("Ольга", "Петрова")

reviewer_one = Reviewer("Татьяна", "Иванова")
reviewer_two = Reviewer("Дмитрий", "Дмитриев")

student_one = Student("Игорь", "Сосин", "м")
student_two = Student("Марина", "Королёва", "ж")

mentor_one.courses_attached += ["Java", "C++"]
mentor_two.courses_attached += ["Python", "Go"]

lecturer_one.courses_attached += ["Java", "C++"]
lecturer_two.courses_attached += ["Python", "Go"]

reviewer_one.courses_attached += ["Python", "Go"]
reviewer_two.courses_attached += ["Java", "C++"]

student_one.courses_in_progress += ["Python", "Java", "Go"]
student_two.courses_in_progress += ["Python", "C++"]

student_one.finished_courses += ["C++"]
student_two.finished_courses += ["Java", "Go"]

reviewer_one.rate_student(student_one, "Python", 9)
reviewer_one.rate_student(student_one, "Python", 10)
reviewer_one.rate_student(student_one, "Java", 7)

reviewer_two.rate_student(student_two, "Python", 9)
reviewer_two.rate_student(student_two, "Python", 8)
reviewer_two.rate_student(student_two, "C++", 8)

student_one.rate_lecture(lecturer_one, "Java", 8)
student_one.rate_lecture(lecturer_two, "Python", 5)
student_one.rate_lecture(lecturer_two, "Go", 7)
student_two.rate_lecture(lecturer_two, "Go", 9)
student_two.rate_lecture(lecturer_one, "C++", 9)

print(student_one.__gt__(student_two))
print(student_one.__eq__(student_two))
print(lecturer_one.__lt__(lecturer_two))
print(lecturer_two.__eq__(lecturer_one))

print(lecturer_one.__dict__)
print(lecturer_two.__dict__)

students = [student_one, student_two]
lecturers = [lecturer_one, lecturer_two]


def callculate_grades_student(students, course):
    total_grade = 0
    count = 0

    for student in students:
        if course in student.grades:
            for grade in student.grades[course]:
                total_grade += grade
                count += 1

    if count == 0:
        return None

    return total_grade / count


def callculate_grades_lecturer(lecturers, course):
    total_grade = 0
    count = 0

    for lecturer in lecturers:
        if course in lecturer.grades:
            for grade in lecturer.grades[course]:
                total_grade += grade
                count += 1

    if count == 0:
        return None

    return total_grade / count


print(callculate_grades_student(students, "Python"))
print(callculate_grades_lecturer(lecturers, "Java"))
