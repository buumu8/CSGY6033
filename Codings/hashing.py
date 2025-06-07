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
        else:
            # Quadratic Probing
            j = 1
            while j < m:
                h = (item + a * j + b * (j**2)) % m
                if res[h] == " ":
                    res[h] = f"{item}"
                    break
                j += 1
    print("quad:\t", res)


def double_hash(A, m):
    res = [" "] * m
    for a in A:
        i = a % m
        if res[i] == " ":
            res[i] = f"{a}"
        else:
            # Double Hash
            # h_2 = ((k + 1)**2)%m
            h = ((a + 1) ** 2) % m
            j = 1
            while j < m:
                ind = (i + j * h) % m
                if res[ind] == " ":
                    res[ind] = f"{a}"
                    break
                j += 1
                # print(a, i, j, h, ind)
    print("double:\t", res)


arr = [2, 23, 14, 27, 16, 20, 21, 29, 37, 65, 39]
hash_chain(arr, 13)
linear_probe(arr, 13)
quad_probe(arr, 13, 1, 2)
double_hash(arr, 13)
