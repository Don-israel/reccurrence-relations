def myfunction1(n):
    """
    Recurrence: T(n) = T(n/2) + T(n/3) + O(n)
    Time Complexity: O(n log n)
    """
    if n <= 0:
        return
    for i in range(0, n+1):
        print("Codingal")
    myfunction1(n//2)   # integer division to avoid infinite recursion
    myfunction1(n//3)


def myfunction2(n):
    """
    Recurrence: T(n) = T(n-1) + O(1)
    Time Complexity: O(n)
    """
    if n <= 1:
        return
    print("Codingal")
    myfunction2(n-1)


# Driver code
print("Running myfunction1 with n=5")
myfunction1(5)

print("\nRunning myfunction2 with n=5")
myfunction2(5)
