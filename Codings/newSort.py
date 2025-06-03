import math


def sumOfSeries(n):
    return sum([i for i in range(1, n)])


def new_sort(A, s=0, f=None):
    if f is None:
        f = len(A) - 1  # Default to sort entire array if f is not provided

    sorted_flag = False
    p = 0
    c = 0
    while not sorted_flag:
        sorted_flag = True
        p = p + 1

        c1 = 0
        c2 = 0
        # First pass: starting at s+1, step 2
        i = s + 1
        while i < f:
            if A[i] > A[i + 1]:
                c1 = c1 + 1
                A[i], A[i + 1] = A[i + 1], A[i]
                sorted_flag = False
            i += 2
        print(f"pass {p} odd : {A} compare: {c1}")
        # Second pass: starting at s, step 2
        i = s
        while i < f:
            if A[i] > A[i + 1]:
                c2 = c2 + 1
                A[i], A[i + 1] = A[i + 1], A[i]
                sorted_flag = False
            i += 2
        print(f"pass {p} even: {A} compare: {c2}")
        c = c + c1 + c2
    print(f"total comparisons: {c}, bubble sort is {sumOfSeries(len(A))}")
    return A


A = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
print("Before:", A)
new_sort(A)
print("After: ", A)
