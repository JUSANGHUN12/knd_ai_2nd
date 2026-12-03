# workers = ["김안전", "이작업", "박관리", "정안전"]
# scores = [78, 65, 92, 45]

# # (1) 명단을 하나씩 순회
# for worker in workers:
#     print(f"{worker} 점검 중...")

# # (2) 번호(i)로 두 명단을 함께 : 같은 번호 = 같은 사람
# for i in range(0,4):
#     print(f"{workers[i]}: {scores[i]}점")

# # (3) range로 N명 시뮬레이션
# for n in  range(1,5):
#     print(f"작업자 {n}번 입장")

# # (4) 문자열 순회 : 카메라 ID를 한 글자씩
# for ch in "CAM07":
#     print(ch, end=" ")

# count = 0
# while count < 6:
#     print(f"알림 #{count + 1}")
#     count += 1

# # (2) 조건을 만족할 때까지 : 누적 100 이상이 될 때까지 25씩
# total = 0
# while total < 100:
#     total += 25
#     print(f"누적 {total}")

# # (3) 카운트다운
# sec = 3
# while sec > 0:
#     print(f"대피 {sec}초 전")
#     sec -= 1
# print("대피 시작")

exit_cmds = ["q", "quit", "종료"]
total = 0

while True:
    cmd = input("위험 점수 입력 (q로 종료): ").strip().lower()
    if cmd in exit_cmds:
        print("종료")
        break
    elif not cmd:              # 빈 입력은 무시하고 다시 묻기
        continue
    total += int(cmd)
    print(f"입력 {cmd}점, 누적 {total}점")

print(f"최종 누적 {total}점")