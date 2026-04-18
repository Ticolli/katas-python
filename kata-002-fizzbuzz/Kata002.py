def fizzbuzz_stage1(n):
    result = ""
    if n % 3 == 0:
        result += "Fizz"
    if n % 5 == 0:
        result += "Buzz"
    return result or str(n)

def fizzbuzz_stage2(n):
    Fizz = ""
    Buzz = ""
    if n % 3 == 0:
        Fizz += "Fizz"
    if n % 5 == 0:
        Buzz += "Buzz"
    for digit in str(n):
        if digit == '3':
            Fizz += "Fizz"
        elif digit == '5':
            Buzz += "Buzz"
    return Fizz+Buzz or str(n)

for i in range(1, 101):
    print(f"Stage 1({i}) : {fizzbuzz_stage1(i)} \nStage 2({i}) : {fizzbuzz_stage2(i)}")
