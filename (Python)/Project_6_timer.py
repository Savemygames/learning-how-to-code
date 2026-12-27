import time as t


while True:
    time = int(input("Enter Time: "))

    for x in range(time , 0 , -1):
        seconds  :int = x % 60
        mimutes  :int = int(x / 60) % 60
        hours  :int = int(x / 3600)
        print(f"{hours:02}:{mimutes:02}:{seconds:02}")
        t.sleep(1)

    print("Time's up!")