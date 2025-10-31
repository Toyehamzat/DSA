def exponential_growth(n, factor, days):
    result = []

    for day in range(days + 1):
        if day == 0:
            result.append(n)
        else:
            result.append(result[-1] * factor)
    return result
