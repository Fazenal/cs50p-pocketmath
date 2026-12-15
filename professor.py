import random

def main():
    score = 0
    level = get_level()
    for i in range(10):
        a = generate_integer(level)
        b = generate_integer(level)
        c = a + b
        for j in range(3):
            try:
                answer = int(input((f"{a} + {b} = ")))
                if answer == c:
                    score += 1
                    break
                else:
                    print("EEE")
            except ValueError:
                print("EEE")
        try:
            if answer != c:
                print(f"{a} + {b} = {c}")
        except UnboundLocalError:
            print(f"{a} + {b} = {c}")
    print(f"Score: {score}")

def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level in [1,2,3]:
                return level
        except ValueError:
            continue

def generate_integer(level):
    if level == 1:
        return random.randint(0, 9)
    if level == 2:
        return random.randint(10, 99)
    if level == 3:
        return random.randint(100, 999)

if __name__ == "__main__":
    main()
