# print("python", "Java", sep=" , ", end="?")
# print("무엇이 더 재밌을까요?")

# import sys
# print("python", "Java", file=sys.stdout)
# print("python", "Java", file=sys.stderr)

import sys
print("Python", "Java", file=sys.stdout)
print("Python1", "Java1", file=sys.stderr)

print("계산 결과: 10", file=sys.stdout)
print("Warning: 데이터가 부족합니다.", file=sys.stderr)

import sys
print("이건 stdout 출력입니다.", file=sys.stdout)
print("이건 stderr 출력입니다.", file=sys.stderr)


# 시험 성적
# scores = {"수학": 0, "영어": 50, "코딩": 100}
# for subject, score in scires.items():
#     #print(subject, score)
#     print(subject.ljust(8), str(score).rjust(4), sep=":")


# 은행 대기순번표
# 001, 002, 003, ...
# for num in range(1, 21):
#     print("대기번호 : " + str(num).zfill(3))


# answer = input("아무 값이나 입력하세요 : ")
# answer = 10
# print(type(answer))
# print("입력하신 값은 " + answer + "입니다.")
