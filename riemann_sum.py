import function as f

def method(a, b, n):

    s = 0
    negate = False

    if b < a:
        negate = True
        temp = b
        b = a
        a = temp

    step = (b - a) / n
    i = a

    while i < b:

        j = i + step
        midpoint = (i + j) / 2
        s += (step * f.function(midpoint))

        i += step

    if negate:
        s = 0 - s

    return s

if __name__ == "__main__":
    print(method(10, 0, 1000000))

