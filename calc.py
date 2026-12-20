def average(values):
    total = 0
    count = 0
    for v in values:
        total += v
        count += 1
    if count == 0:
        raise ValueError("average requires at least one value")
    return total / count


def last_item(items):
    return items[-1]
