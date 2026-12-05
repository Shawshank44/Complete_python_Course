'''
The time module in Python is a built-in module used to work with time-related operations such as getting the current time,
pausing program execution, measuring execution time, and formatting dates and times.

Important functions :
| Function              | Purpose                                     |
| --------------------- | ------------------------------------------- |
| `time.time()`         | Returns current time in seconds since epoch |
| `time.ctime()`        | Converts timestamp into readable time       |
| `time.sleep()`        | Pauses program execution                    |
| `time.localtime()`    | Returns local date and time                 |
| `time.gmtime()`       | Returns UTC date and time                   |
| `time.strftime()`     | Formats date and time                       |
| `time.strptime()`     | Converts a string into a time structure     |
| `time.perf_counter()` | Measures execution time                     |


'''
import time

print(time.time()) # Returns the current Unix timestamp.


# time.sleep() - Pauses execution for a specified number of seconds.
print("Hello")
time.sleep(3)
print("Welcome")

# time.ctime() - Displays the current date and time in readable format.
print(time.ctime())

# time.localtime()
t = time.localtime()
print(t)
print(t.tm_year)
print(t.tm_mon)
print(t.tm_mday)
print(t.tm_hour)
print(t.tm_min)
print(t.tm_sec)

# time.strftime() - Used to display date and time in a particular format.
print(time.strftime("%d-%m-%Y", t))
print(time.strftime("%H:%M:%S", t))
'''
Common format codes :
| Code | Meaning        | Example  |
| ---- | -------------- | -------- |
| `%d` | Day            | 05       |
| `%m` | Month          | 12       |
| `%Y` | Year           | 2026     |
| `%H` | Hour (24-hour) | 14       |
| `%I` | Hour (12-hour) | 02       |
| `%M` | Minutes        | 30       |
| `%S` | Seconds        | 45       |
| `%A` | Weekday        | Saturday |
| `%B` | Month name     | December |
| `%p` | AM/PM          | PM       |

'''
# Measuring execution time :
start = time.perf_counter()

for i in range(1000000):
    pass

end = time.perf_counter()
print("Execution time:", end - start)

# Remember: The time module is particularly useful for delays, timestamps, and measuring program execution time.
