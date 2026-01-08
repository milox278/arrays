def second_largest(a):
    largest = max(a)
    sl = None
    for x in a:
        if x != largest:
            if sl is None or x > sl:
                sl = x
    return sl

def maxmin_diff(a):
    smallest = min(a)
    largest = max(a)
    return largest - smallest

def median(a):
    a.sort()
    return a[len(a)//2]

def smallest_largest(a):
    return (min(a),max(a))

def as_string(a):
    return "-".join(str(x) for x in a)