import sys

def collatz(number):
    if number % 2 == 0:
        result = number//2
        print(str(result), end=' ')
        return result
    else:
        result = 3 * number + 1
        print(str(result), end=' ')
        return result



while True:
    try: 
        while True:
            print("Please enter integer to test Collatz sequence")
            test_case = int(input("> "))
            break

        print(test_case, end=' ')
        while test_case != 1:
            test_case = collatz(test_case)
        
        print()
    
    except KeyboardInterrupt:
        sys.exit()

    except ValueError:
        print("Error: Must enter an integer")

