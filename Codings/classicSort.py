def insertionSort(A):
    for i in range(len(A)):
        for j in range(i, 0, -1):
            if A[j] < A[j - 1]:
                A[j], A[j - 1] = A[j - 1], A[j]
            else:
                break
    print(A)


def reverse(A, i, j):
    ind = j
    for k in range(i, (j + i + 1) // 2, 1):
        A[k], A[ind] = A[ind], A[k]
        ind -= 1
    return A


def RSort(A, i, j):
    for a in range(i, j - 1, 1):
        min_index = a
        for b in range(a + 1, j, 1):
            if A[b] < A[min_index]:
                min_index = b
        reverse(A, a, min_index)
    print(A)


def bubbleSort(A):
    made_swap = True
    while made_swap:
        made_swap = False
        for i in range(len(A) - 1):
            if A[i + 1] < A[i]:
                A[i + 1], A[i] = A[i], A[i + 1]
                made_swap = True
    print(A)


def bubbleUpdate(A):
    for k in range(len(A) - 1, 0, -1):
        made_swap = False
        for i in range(k):
            if A[i + 1] < A[i]:
                A[i], A[i + 1] = A[i + 1], A[i]
                made_swap = True
        if made_swap is False:
            break
    print(A)


A = [5, 4, 3, 2, 1, 0]
insertionSort(A.copy())
print(reverse(A.copy(), 0, len(A) - 1))
RSort(A.copy(), 0, len(A))
bubbleSort(A.copy())
bubbleUpdate(A.copy())

B = [
    19,
    24,
    12,
    7,
    89,
    16,
    10,
    2,
    76,
    35,
    64,
    77,
    2,
    13,
    85,
    46,
    55,
    93,
    25,
    48,
    63,
    62,
    59,
    35,
    28,
    83,
    81,
    24,
    16,
    5,
    11,
    10,
    80,
    70,
    60,
]

bubbleSort(B)
