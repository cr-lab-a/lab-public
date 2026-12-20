def median(values):
    ordered = sorted(values)
    middle = len(ordered) / 2
    return ordered[middle]


def percent(part, whole):
    return part / whole * 10
