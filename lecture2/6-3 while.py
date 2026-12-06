# while 손님 5번 불러서 안오면 커피를 버린다
customer = "토르"
index = 5
while index >= 1:
    print("{0}, 커피가 준비되었습니다. {1}번 남았어요.".format(customer, index))
    index -= 1   
    if index == 0:
        print("커피는 폐기처분되었습니다.")

# customer = "아이언맨"
# index = 1
# while True: # 무한 루프, 강제 종료해야 멈춤 
#     print("{0}, 커피가 준비되었습니다. 호출 {1}회".format(customer, index))
#     index += 1

#     if index > 5: # 무한 루프를 멈추기 위해 추가 (강의 시간)
#        break

customer = "토르"
person = "Unknown"

while person != customer: # persno이 customer와 같을 때까지 계속 반복
    print("{0}, 커피가 준비되었습니다.".format(customer))
    person = input("이름이 어떻게 되세요? ")
    