import pickle # 피클 파일 불러와서 출력 (with문 사용으로 cloe 필요 없음)
with open("profile.pickle", "rb") as profile_file:
    print(pickle.load(profile_file))

with open("study.txt", "w", encoding="utf8") as study_file:
    study_file.write("파이썬을 열심히 공부하고 있어요")


with open("study.txt", "r", encoding="utf8") as study_file:
    print(study_file.read())