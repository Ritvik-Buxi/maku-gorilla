import math
def f(x):
    if x <= 0:
        raise ValueError("f:argument must be greater than zero")
    return math.sqrt(x) + 2
def g(x):
    y = f(x)
    print(y>2)
try:
    g(1)
    g(-1)
except Exception:
    print("Exception", Exception.__name__)
