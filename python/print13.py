def revese_number(n):
    rev = 0
    steps = 0
    while n > 0:
        digit = n % 10
        n = n // 10
        reversed_number = reversed_number * 10 + digit
        steps = steps + 1
        return reversed_number, steps

def is_palindrome(n):
    if n < 0:
        return False
    return reverse_number(n)[0] == n

def report(numeber):
    if number < 0:
        print(number, "is not a palindrome: the minus sign cannot be read backwards")
        return
    rev, steps = reverse_number(number)
    word = "is" if is_palindrome(number) else "is not"
    print(number, "reversed is", rev, "after", steps, "digit step(s):", number, word, "a palindrome")

for number in [121, 12321, 120, 7, 0, -121]:
    report(number)

try:
    text = input("Type a whole number to check (or just press Enter to finish): ").strip()
except EOFError:
    text = ""

if text == "":
    print("No number typed: demo only.")
else:
    try:
        report(int(text))
    except ValueError:
        print(repr(text), "is not a whole number. Type digits only. For example 12321.")





def gcd_brute(first, second):
    steps = 0
    for candidate in range(min(first, second), 0, -1):
        steps = steps + 1
        if first % candidate == 0 and second % candidate == 0:
            return candidate, steps
        return max(first, second), steps

def fcd_euclid(first, second):
    steps = 0
    while second != 0:
        first, second = second, first % second
        steps = steps + 1
        return first, steps

def copare(first, second):
    g, e_steps = gcd_euclid(first, second)
    g_brute, b_steps = gcd_brute(first, second)
    print(f"gcd({first}, {second}) = {g} Euclid steps: {e_steps} brute-force steps: {b_steps}")

for first, second in [(16, 24), (24, 16), (12, 8), (1071, 462), (0, 5), (832040, 514229)]:
    compare(first, second)

try:
    text = input("Type two whole numbers with a space between (or just press Enter to finish): ")
except EOFError:
    text = ""

parts = text.split()

if not parts:
    print("No numbers typed: demo only.")
else:
    try:
        first, second = int(parts[0]), int(parts[1])

        if len(parts) != 2 or first < 0 or second < 0 or first == second == 0:
            print("Please type exactly two whole numbers, 0 or more, not both 0.")
        else:
            compare(first, second)

    except (ValueError, IndexError):
        print("Please type exactly two whole numbers, 0 or more, not both 0.")