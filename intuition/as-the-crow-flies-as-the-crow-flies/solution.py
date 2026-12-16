import math

def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    outs = []
    for i in range(len(a)):
        outs.append(b[i] - a[i])
    return math.sqrt(sum(o**2 for o in outs))