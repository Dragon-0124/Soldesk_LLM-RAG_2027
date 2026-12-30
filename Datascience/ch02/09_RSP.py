"""
chapter 2 — Rock Scissors Papers v1:
"""

import random

random.seed(3)  # 결과를 고정한다(챕터 01). 실제 게임에서는 이 줄을 삭제한다

hand = ["Scissors", "Rock", "Paper"]

# TODO 1. 사용자의 손을 input() 으로 입력받는다
phand = input("Player's hand(Scissors, Rock, Paper) : ")
# TODO 2. 컴퓨터의 손을 random.choice(손) 으로 고른다
chand = random.choice(hand)
# TODO 3. 무승부 → 승리 → 패배 순서로 판정해 출력한다
#         출력 예: 사용자 바위 · 컴퓨터 가위 → 승리
"""
if phand == chand:
    print("Draw(Computer : {})".format(chand))
else:
    if phand == "Scissors":
        if chand == "Paper":
            print("Win(Computer : {})".format(chand))
        else:
             print("Lose(Computer : {})".format(chand))
    elif phand == "Rock":
        if chand == "Scissors":
            print("Win(Computer : {})".format(chand))
        else:
            print("Lose(Computer : {})".format(chand))
    else:
        if chand == "Rock":
            print("Win(Computer : {})".format(chand))
        else:
            print("Lose(Computer : {})".format(chand))


if phand == chand:
    result = "Draw"
elif(phand == "Rock" and chand == "Scissors") or\
    (phand == "Scissors" and chand == "Paper") or\
    (phand == "Paper" and chand == "Rock"):
    result = "Win"
else:
    result = "Lose"
print(result)
"""

print(["Draw", "Win", "Lose"][(hand.index(phand) - hand.index(chand)) % 3], " - Computer : {}".format(chand)) # Kingmini recommend
