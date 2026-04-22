def a():
    try:
        fs = open("/notthere")
    except IOError:
        print("The file does not exist, exiting gracefully")
    print("This line will always print")

"""def b():
    try:
        fh = open("abc.txt")
    try:
        fh1 = open("new1.txt","r")
    except ValueError:
        print("The file does not exist, exiting gracefully")"""

"""def c():
    sqrs = [x**2 for x in range(10)]
    i = 0
    while True:
        return sqrs[i]
        i += 1
ret = c().next()"""