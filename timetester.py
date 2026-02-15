import time
from timeextension.timemin import log_minute

minutes_passed = 0

for i in range(1, 181):  # Counts 180 seconds (3 minutes)
    time.sleep(1)
    print(f'{i} seconds have gone!',end= "\r")
    
    # Check if exactly 60 seconds have passed
    if i % 60 == 0:
        minutes_passed += 1
        log_minute(minutes_passed)