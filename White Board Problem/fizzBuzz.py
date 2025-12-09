# Zachary Blum      12/8/2025
# Lab 11 - compelting the fizzbuzz using modulus and adding a bazz after being divisable by 7

def fizzBuzzGame(n):
    output = []
    for i in range(1, n + 1):
        if (i % 3 == 0) and (i % 5 == 0) and (i % 7 == 0):
            output.append("FizzBuzzBazz")
            
        elif (i % 3 == 0) and (i % 5 == 0):
            output.append("FizzBuzz")
        
        elif (i % 3 == 0) and (i % 7 == 0):
            output.append("FizzBazz")

        elif (i % 7 == 0) and (i % 5 == 0):
            output.append("BuzzBazz")

        elif (i % 3) == 0:
            output.append("Fizz")

        elif (i % 5) == 0:
            output.append("Buzz")

        elif (i % 7) == 0:
            output.append("Bazz")

        else:
            output.append(str(i))

    return output

def fizzBuzzGameDict(n):
    output = []
    fizzCount = 0
    buzzCount = 0
    bazzCount = 0
    for i in range(1, n + 1):
        fizzCount = fizzCount + 1
        buzzCount = buzzCount + 1
        bazzCount = bazzCount + 1
        if fizzCount == 3 and buzzCount == 5 and bazzCount == 7:
            output.append("FizzBuzzBazz")
            fizzCount = 0
            buzzCount = 0
            bazzCount = 0

        elif fizzCount == 3 and buzzCount == 5:
            output.append("FizzBuzz")
            fizzCount = 0
            buzzCount = 0

        elif fizzCount == 3 and bazzCount == 5:
            output.append("FizzBazz")
            fizzCount = 0
            bazzCount = 0

        

        elif buzzCount == 5 and bazzCount == 7:
            output.append("FizzBuzz")
            buzzCount = 0
            bazzCount = 0

        elif fizzCount == 3:
            output.append("Fizz")
            fizzCount = 0

        elif buzzCount == 5:
            output.append("Buzz")
            buzzCount = 0

        elif bazzCount == 7:
            output.append("Bazz")
            bazzCount = 0
        else:
            output.append(str(i))

    return output

def main():
    answer = fizzBuzzGame(100)
    print(answer)
    answer = fizzBuzzGameDict(100)
    print(answer)

if __name__ == "__main__":
    main()