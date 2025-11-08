import math
from datetime import datetime

def total_cost(calls:list[str]) -> int:
    total_talks = {}
    for call in calls:
        current_call_data = call.split()
        current_call_date = datetime.strptime(current_call_data[0], "%Y-%m-%d")
        current_call_duration = int(current_call_data[2])
        minute_duration = math.ceil(current_call_duration / 60)

        if  current_call_date in total_talks:
            total_talks[current_call_date] += minute_duration
        else: 
            total_talks[current_call_date] = minute_duration
        
    total_cost = 0
    for _, duration in total_talks.items():
       if duration <= 100:
              total_cost += duration * 1
       else:      
          minute_over_one_coin = duration - 100
          total_cost += 100 + (minute_over_one_coin * 2)

    return total_cost

if __name__ == '__main__':
    assert total_cost(("2014-01-01 01:12:13 181", "2014-01-02 20:11:10 600", "2014-01-03 01:12:13 6009", "2014-01-03 12:13:55 200")) == 124