# class Student:
#     def __init__(self, name, age, location):
#         self.name = name
#         self.age = age
#         self.location = location

#     def __str__(self):
#         return f"Name: {self.name}, Age: {self.age}, Location: {self.location}"

# class Classroom:
#     def __init__(self, *students_info):
#         self.students = []
#         for info in students_info:
#             self.add_student(*info)

#     def add_student(self, name, age, location):
#         student = Student(name, age, location)
#         self.students.append(student)

#     def list_students(self):
#         for student in self.students:
#             print(student) 

# # 여러 학생 정보를 넣어 Classroon 인스턴스를 생성합니다.
# classroom = Classroom(('이상욱', 47, '서울'), ('홍길동', 16, '부산'), ('김철수', 15, '대구'))
# # 학생들의 목록을 출력합니다.
# classroom.list_students()

# # # 두 번째 Classroom 인스턴스를 생성합니다.
# # classroom2 = Classroom(('박영희', 17, '인천'), ('최민수', 16, '광주'), ('이민호', 18, '대전'))

# # # classroom2에 있는 학생들의 목록을 출력합니다.
# # classroom2.list_students()

# 강의 시간
class student:
    def __init__(self, name, age, location):
        self.name = name
        self.age = age
        self.location = location

    # print(객체)를 했을 때 출력될 형태를 지정합니다.
    def __str__(self):
        return "Name : {0}, Age: {1}, Location: {2}".format(self.name, self.age, self.location)        

student1 = student("이상욱", 47, "서울")
student2 = student("홍길동", 16, "부산")
student3 = student("김철수", 15, "대구")

# 학생 정보 출력
print(student1)
print(student2)
print(student3)

print(student1.name) # class에서는 각 객체의 속성을 따로 뽑아낼 수 있음 
print(student1.age)
print(student1.location)

def student_info(name, age, location):
    return "Name : {0}, Age: {1}, Location: {2}".format(name, age, location)
    
student1 = student_info("이상욱", 47, "서울")
student2 = student_info("홍길동", 16, "부산")
student3 = student_info("김철수", 15, "대구")
    
print(student1)
print(student2)
print(student3)