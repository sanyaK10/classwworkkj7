def isleapyear(year: int) -> bool:
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
def daysinmonth(month: int, year: int) -> int:
    if month == 2:
        return 29 if isleapyear(year) else 28
    elif month in [4, 6, 9, 11]:
        return 30
    else:
        return 31
def datetodays(day: int, month: int, year: int) -> int:
    days = 0
    for y in range(1, year):
        days += 366 if isleapyear(y) else 365
    for m in range(1, month):
        days += daysinmonth(m, year)
    days += day
    return days
def daysbetweendates(d1: int, m1: int, y1: int, d2: int, m2: int, y2: int) -> int:
    days1 = datetodays(d1, m1, y1)
    days2 = datetodays(d2, m2, y2)
    return abs(days2 - days1)
print(daysbetweendates(6, 3, 26, 1, 1, 2026))
