# Zachary Blum      12/8/2025
# Lab 11 - create two functions that check if a function is a palandrone through iteration or recusion

def isPalindromeIterative(s):
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1

    return True

def isPalindromeRecusrsive(s):
    if len(s) <= 1:
        return True
    
    if s[0] != s[-1]:
        return False
    return isPalindromeRecusrsive(s[1:-1])

def main():
    s = input("Please enter a string: ")
    answer = isPalindromeIterative(s)
    print(answer)
    answer = isPalindromeRecusrsive(s)
    print(answer)

if __name__ == "__main__":
    main()