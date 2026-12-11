import cmath as cm

def exmln(x, y):
    a = x if type(x) == str else num(x)
    b = y if type(y) == str else num(y)
    return f"eml({a}, {b})"

def exp(n):
    return exmln(n, 1)

def log(n):
    return exmln(1, exp(exmln(1, n)))

def sub(x, y):
    return exmln(log(x), exp(y))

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

def root(x, y=2):
    return power(x, recp(y))

def num(n):
    if n == 1:
        return "1"
    if n < 1:
        return sub(num(n + 1), num(1))
    if n > 1:
        return sub(num(0), num(-n))

def eml(x, y):
    if y == 0:
        return cm.inf
    return cm.exp(x) - cm.log(y)

def clean(n, precision=10):
    n = complex(n)

    real = round(n.real, precision)
    imag = round(n.imag, precision)

    if imag == 0:
        return real
    if real == 0:
        return imag * 1j

    return complex(real, imag)


def split_eml(expression):
    """Split an eml(x, y) expression into its two arguments."""
    expression = expression.strip()

    if not expression.startswith("eml(") or not expression.endswith(")"):
        raise ValueError("Invalid EML expression")

    expression = expression[4:-1]
    depth = 0

    for i, char in enumerate(expression):
        if char == '(':
            depth += 1
        elif char == ')':
            depth -= 1
        elif char == ',' and depth == 0:
            return expression[:i].strip(), expression[i+1:].strip()

    raise ValueError("Could not find argument separator")

def pretty(expression, indent=0):
    """Recursively pretty-print an EML expression."""
    expression = expression.strip()

    if not expression.startswith("eml("):
        return " " * indent + expression

    x, y = split_eml(expression)

    return (
        " " * indent + "eml(\n"
        + pretty(x, indent + 2) + ",\n"
        + pretty(y, indent + 2) + "\n"
        + " " * indent + ")"
    )

def calcit(script):
    print(script)
    print("---")
    # print(pretty(script))
    return clean(eval(script))

def main():
    script = div(log(-1), root(-1))

    print(calcit(script))

if __name__ == "__main__":
    main()
