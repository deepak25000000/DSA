def func(N):
    if N == 1:
        return 1
    return N + func(N-1)

print(func(30))

'''
TC = O(N)
Space = O(N)
'''
def factorial(n):
    if n == 1:
        return 1
    return factorial(n-1) * n

print(factorial(5))