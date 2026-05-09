# Date: 17-02-2026
# Assignment Name: Logic Builder

def logic_builder_demo():
    """
    Implements a set of logical operations: FizzBuzz and Prime number checking.
    """
    print("--- Logic Builder Challenges ---")
    
    # Step 1: FizzBuzz Logic up to 20
    print("\n[Challenge 1: FizzBuzz]")
    for i in range(1, 16):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz", end=" ")
        elif i % 3 == 0:
            print("Fizz", end=" ")
        elif i % 5 == 0:
            print("Buzz", end=" ")
        else:
            print(i, end=" ")
    print() # newline
            
    # Step 2: Prime Number Checking Logic
    print("\n[Challenge 2: Prime Numbers between 10 and 30]")
    primes = []
    for num in range(10, 31):
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        
        # Step 3: Append if logic passes
        if is_prime:
            primes.append(num)
            
    print(f"Prime numbers found: {primes}")

if __name__ == "__main__":
    logic_builder_demo()
