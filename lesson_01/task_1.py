from datetime import datetime, date, timedelta

def checkio(date_one: datetime, date_two: datetime) -> int:
    counter = 0
    current_date = date_one
    while current_date <= date_two:
        if current_date.weekday() == 5 or current_date.weekday() == 6:
            counter += 1
        current_date += timedelta(days=1)    

    return counter

if __name__ == '__main__':
    assert checkio(date(2013, 9, 18), date(2013, 9, 23)) == 2, "1st example"
    assert checkio(date(2013, 1, 1), date(2013, 2, 1)) == 8, "2nd example"
    assert checkio(date(2013, 2, 2), date(2013, 2, 3)) == 2, "3rd example"