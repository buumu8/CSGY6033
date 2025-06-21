def hash_chain(A, m):
    res = [" "] * m

    for a in A:
        i = a % m
        if res[i] == " ":
            res[i] = f"{a}"
        else:
            res[i] = f"{res[i]}->{a}"

    print("chain:\t", res)


def linear_probe(
    A,
    m,
):
    res = [" "] * m
    empty = m
    for a in A:
        i = a % m
        while empty > 0:
            if res[i] == " ":
                res[i] = f"{a}"
                empty -= 1
                break
            i = (i + 1) % m
    print("linear:\t", res)


def quad_probe(A, m, a, b):
    res = [" "] * m
    for item in A:
        i = item % m
        if res[i] == " ":
            res[i] = f"{item}"
            # print(f"{item} % {m} = {i}")
        else:
            # Quadratic Probing
            j = 1
            # print(f"{item} % {m} = {i} duplicated!!")
            while j < m:
                h = (item + a * j + b * (j**2)) % m
                if res[h] == " ":
                    res[h] = f"{item}"
                    # print(f"  h({item},{j}) = {h}")
                    break
                j += 1
    print("quad:\t", res)


def double_hash_with_quad(A, m):
    res = [" "] * m
    for a in A:
        print(f"{a}: ", end="")
        added = False
        prev = 0
        for i in range(m):
            h = (prev + (a + 2 * i + 3 * (i**2))) % m
            prev = h
            if res[h] == " " and not added:
                res[h] = f"{a}"
                added = True
                print("->", end="")
            print(f"{h} ", end="")
            # print(f"H({a},{i}) % {m} = {h}")
        print("")

    print("double w/ quad:\t", res)


def double_hash_with_doub(A, m):
    res = [" "] * m
    for a in A:
        print(f"{a}: ", end="")
        added = False
        jump = (a**2 + a + 1) % m
        h_orign = a % m
        for i in range(m):
            h = (h_orign + (i * jump)) % m
            if res[h] == " " and not added:
                res[h] = f"{a}"
                added = True
                print("->", end="")
            print(f"{h} ", end="")
            # print(f"H({a},{i}) % {m} = {h}")
        print("")

    print("double w/ doub:\t", res)


def quad_probe2(A, m, a, b):
    res = [" "] * m
    for item in A:
        i = item % m
        # Quadratic Probing
        j = 0
        # print(f"{item} % {m} = {i} duplicated!!")
        while j < m:
            h = (item**2 + a * j + b * (j**2)) % m
            print(f"  h({item},{j}) = {h}")
            if res[h] == " ":
                res[h] = f"{item}"
                break
            j += 1
    print("quad:\t", res)


def double_hash_with_doub2(A, m):
    res = [" "] * m
    for a in A:
        print(f"{a}: ", end="")
        added = False
        jump = (a**2 + 3) % m
        h_orign = a**2 % m
        for i in range(m):
            h = (h_orign + (i * jump)) % m
            if res[h] == " " and not added:
                res[h] = f"{a}"
                added = True
                print("->", end="")
            print(f"{h} ", end="")
            # print(f"H({a},{i}) % {m} = {h}")
        print("")

    print("double w/ doub:\t", res)


# arr = [2, 23, 14, 27, 16, 20, 21, 29, 37, 65, 39]
arr = [45, 345, 113, 118, 20, 130, 83, 325, 22, 39, 24, 65]
print(f"A = \t{arr}")
hash_chain(arr, 17)
linear_probe(arr, 17)
quad_probe(arr, 17, 2, 3)
# double_hash_with_quad(arr, 17)
double_hash_with_doub(arr, 17)
A = [3, 10, 31, 17, 38, 39, 73]
quad_probe2(A, 7, 1, 1)
double_hash_with_doub2(A, 7)
