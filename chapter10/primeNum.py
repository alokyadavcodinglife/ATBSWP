import time

def get_primes_sieve(limit):
    """
    Finds all prime numbers up to 'limit' using the Sieve of Eratosthenes
    and returns a tuple containing the list of primes and the execution time.
    """
    start_time = time.perf_counter()
    
    is_prime = [True] * (limit + 1)
    if limit >= 0:
        is_prime[0] = False
    if limit >= 1:
        is_prime[1] = False
    
    for p in range(2, int(limit**0.5) + 1):
        if is_prime[p]:
            for multiple in range(p * p, limit + 1, p):
                is_prime[multiple] = False
    
    primes = [i for i, is_p in enumerate(is_prime) if is_p]
    
    end_time = time.perf_counter()
    elapsed_time = end_time - start_time
    return primes, elapsed_time

# Example usage:
n = 1000000000
prime_numbers, duration = get_primes_sieve(n)

# Print the highest prime number found
if prime_numbers: # Check if the list is not empty
    print(f"Highest prime number found up to {n} (Sieve): {prime_numbers[-1]}")
else:
    print(f"No prime numbers found up to {n}.")

print(f"Calculation took: {duration:.4f} seconds.")
 