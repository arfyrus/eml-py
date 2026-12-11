def eml(x, y):
    a = x if type(x) == str else num(x)
    b = y if type(y) == str else num(y)
    return f"eml({a}, {b})"

def exp(n):
    return eml(n, 1)

def log(n):
    return eml(1, exp(eml(1, n)))

def sub(x, y):
    return eml(log(x), exp(y))

def add(x, y):
    return sub(x, neg(y))

def mult(x, y):
    return exp(add(log(x), log(y)))

def div(x, y):
    return exp(sub(log(x), log(y)))

def power(x, y):
    # x ^ y
    return exp(mult(y, log(x)))

def neg(n):
    return sub(0, n)

def recp(n):
    return div(1, n)

def root(x, y):
    return power(x, recp(y))

def num(n):
    if n == 1:
        return "1"
    if n < 1:
        return sub(num(n + 1), num(1))
    if n > 1:
        return sub(num(0), num(-n))
