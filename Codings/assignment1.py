def longestSubArray(A):
    my_list = [[A[0]]]
    for i in range(1, len(A)):
        for j, x in reversed(list(enumerate(my_list))):
            # print(j, x, x[-1], A[i])
            if A[i] < x[-1]:
                if j == 0:
                    my_list[0] = [A[i]]
                else:
                    continue
            elif A[i] > x[-1]:
                temp = x.copy()
                temp.append(A[i])
                index = 0
                for k, y in enumerate(my_list):
                    if len(y) == len(temp):
                        index = k
                if len(temp) == len(my_list[index]):
                    my_list[index] = temp
                else:
                    my_list.append(temp)
                break

    print(my_list)


longestSubArray([9, 6, 27, 12, 11, 31, 12, 42, 34, 44, 19, 24, 7, 4, 3, 13, 21])
longestSubArray([6, 13, 3, 10, 4, 2, 7, 15, 9, 1, 5, 8, 12, 14])
