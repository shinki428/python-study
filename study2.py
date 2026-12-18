weight_text = input("今の体重（kg）を入力してEnter: ")

current_weight = float(weight_text)
goal_weight = 90.0

diff = current_weight - goal_weight

if diff <= 0:
    print("目標達成！お疲れ様！")
else:
    print(f"目標の{goal_weight} kg まで、あと{diff:.1f} kg!")