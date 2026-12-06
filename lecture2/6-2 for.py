# print ("대기번호 : 1")
# print ("대기번호 : 2")
# print ("대기번호 : 3")
# print ("대기번호 : 4")

# for waiting_no in [0, 1, 2, 3, 4]: # 리스트 안에 명시된 값을 차례대로 반복
#     print("대기번호 : {0}".format(waiting_no))   

# for waiting_no in range(5): # 0, 1, 2, 3, 4 (0부터 5 미만)
#     print("대기번호 : {0}".format(waiting_no))    

for waiting_no in range(1, 6): # 1부터 6미만까지
    print("대기번호 : {0}".format(waiting_no))

starbucks = ["아이언맨", "토르", "아이엠 그루트"]
for customer in starbucks: # 스타벅스의 손님을 한명씩 부르는
    print("{0}, 커피가 준비되었습니다.".format(customer)) 