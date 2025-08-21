import random

money = 100
total_win = 0
total_lose = 0

while money > 0:
    print('Computer thinks a number from 1 to 100')
    comp_number = random.randint(1, 100)

    # Mỗi lần chơi trừ 5$
    money -= 5

    level = int(input('choose level [1,2,3]? '))
    # 1: easy, 2: medium, 3: hard
    times = 10 if level == 1 else 5 if level == 2 else 3
    is_win = False

    for time in range(times):
        your_num = int(input("Enter your guessing number #" + str(time + 1) + ": "))
        if your_num == comp_number:
            is_win = True
        else:
            if your_num < comp_number:
                print('too low!')
            else:
                print('too high')

        if is_win and time + 1 <= times:
            print("You are Genius!!!!.")
            money += 10   # Thắng được cộng tiền
            total_win += 1
            break

        if time + 1 >= times and not is_win:
            print('---------------------')
            print('Game over!!')
            total_lose += 1

    print('---------------------')
    print(f"Current Money: ${money}")

    # Nếu hết tiền thì tự động dừng
    if money <= 0:
        print("You lost all your money! Game ends.")
        break

    cont = input("Dare to you to play [y/n]: ")
    if cont == 'n' or cont == 'N':
        break
print("======= REPORT =======")
print("Total Wins   :", total_win)
print("Total Losses :", total_lose)
print("Final Money  : $",money)
print("======================")
