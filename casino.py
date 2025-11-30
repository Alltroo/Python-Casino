import random

print("Add funds to your account")
a = int(input())
k = random.randint(1, 100)


def bet():
    global a
    global k
    print("Your bet?")
    b = int(input())
    while b > a:
        print("You are too poor to bet this amount of money.")
        print("Your bet?")
        b = int(input())
        if b <= a:
            break
    if k <= 50:
        k = 0
    if 50 < k <= 80:
        k = 1.3
    if 80 < k <= 90:
        k = 1.5
    if 90 < k <= 97:
        k = 2
    if 97 < k <= 100:
        k = 5
    if k * b > b:
        print("Congratulations! You earned: ", k * b, "$!", "Your current balance is: ", a + b * k, "$.")
        a = a + b * k
    if k * b < b:
        print("Unfortunately, you lost: ", b - k * b, "$!", "Your current balance is: ", a - (b - k * b), "$. LOSER!")
        a = a - (b - k * b)
    if k * b == b:
        print("Um... your money have not changed. You still have: ", b, "$.")
        a = b


while a > 0:
    bet()