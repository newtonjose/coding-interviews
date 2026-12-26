def square_each_number(N: int) -> None:
    """
    Print the square of each number on a separate line.
    """

    # List comprehension
    numbers = [i for i in range(N)]  # O(N) time and O(N) space

    # Pythonic
    numbers = list(range(N))

    # Start at 1 instead of 0
    numbers = list(range(1, N + 1))

    if 1 <= N <= 20:
        for i in range(N):  # O(N) iterations
            print(i * i)

if __name__ == '__main__':
    n = int(input())

    square_each_number(n)
    

# ref.:
# - https://www.geeksforgeeks.org/python/python-convert-number-to-list-of-integers/