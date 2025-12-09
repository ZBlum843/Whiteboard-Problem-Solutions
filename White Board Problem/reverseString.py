# Zachary Blum      12/8/2025
# Lab 11 - create two functions that reverses a string iteratively and recursively

def reverseIterative(s):
    result = ""
    for char in s:
        result = char + result
    return result

def reverseRecusive(s):
    if len(s) <= 1:
        return s
    return reverseRecusive(s[1:]) + s[0]

def main():
    s = input("Please enter a string: ")

    answer = reverseIterative(s)
    print(answer)
    answer = reverseRecusive(s)
    print(answer)

if __name__ == "__main__":
    main()