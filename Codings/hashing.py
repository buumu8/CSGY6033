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


def double_hash(A, m):
    res = [" "] * m
    for a in A:
        i = a % m
        if res[i] == " ":
            res[i] = f"{a}"
            print(f"{a} % {m} = {i}")
        else:
            # Double Hash
            # h_2 = ((k + 1)**2)%m
            # h = ((a + 1) ** 2) % m
            # h = (k**2 + k + 1 ) % m
            # h = (a**2 + a + 1) % m
            j = 1
            h = (a + 2 * j + 3 * (j**2)) % m
            print(f"{a} % {m} = {i} duplicated!! h = {h}")

            while j < m:
                ind = (i + j * h) % m
                if res[ind] == " ":
                    res[ind] = f"{a}"
                    print(f"  ({i} + {j} * {h}) % {m} = {ind}")
                    break
                j += 1
    print("double:\t", res)


# arr = [2, 23, 14, 27, 16, 20, 21, 29, 37, 65, 39]
arr = [45, 345, 113, 118, 20, 130, 83, 325, 22, 39, 24, 65]
print(f"A = \t{arr}")
hash_chain(arr, 17)
linear_probe(arr, 17)
quad_probe(arr, 17, 2, 3)
double_hash(arr, 17)
