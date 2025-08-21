# Function using 1 iteration (direct multiplication)
def multiply_once(a, b):
    return a * b

# Function using N iterations (repeated addition)
def multiply_n_times(a, b):
    result = 0
    for _ in range(abs(b)):  # loop b times
        result += a
    if b < 0:  # handle negative numbers
        result = -result
    return result

# --- Input from user ---
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# --- Using both functions ---
print("\nUsing 1 iteration (direct multiplication):", multiply_once(num1, num2))
print("Using N iterations (loop-based multiplication):", multiply_n_times(num1, num2))
