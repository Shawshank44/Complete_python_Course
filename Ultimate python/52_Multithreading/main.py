'''
Multithreading in Python is a technique that allows a program to run multiple threads concurrently within a single process.
A thread is the smallest unit of execution within a process. Multiple threads share the same memory space but can perform different tasks independently.
It is especially useful for I/O-bound tasks, such as:
- Downloading multiple files.
- Making multiple API requests.
- Reading and writing files.
- Database operations.
- Network communication.

'''
import threading
import time
from concurrent.futures import ThreadPoolExecutor as TE

# Creating threads in Python - Python provides the built-in threading module.
def task(name):
    print(f"{name} started")
    time.sleep(2)
    print(f"{name} completed")

# Create threads
t1 = threading.Thread(target=task, args=("Task 1",))
t2 = threading.Thread(target=task, args=("Task 2",))

# Start threads
t1.start()
t2.start()

# Wait for threads to finish
t1.join()
t2.join()
print("Main thread completed")

'''
Important methods
threading.Thread() - Creates a thread
start() - Starts thread execution
run() - Contains the thread's execution logic
join() - Waits for a thread to finish
is_alive() - Checks whether a thread is running
current_thread() - Returns the current thread

'''

# Using ThreadPoolExecutor - For real-world applications, Python provides concurrent.futures.ThreadPoolExecutor.
def download_file(file_id):
    print(f"Downloading file {file_id}")
    time.sleep(2)
    return f"File {file_id} downloaded"


with TE(max_workers=3) as executor:
    results = executor.map(download_file,["image","PDF","video","exe"])
    for result in results:
        print(result)

'''
Here:
- max_workers=3 means at most three worker threads.
- executor.map() distributes tasks across available workers.
- The with block automatically manages the executor lifecycle.

'''

'''
What is GIL?
GIL stands for Global Interpreter Lock.
In standard CPython, the GIL ensures that only one thread executes Python bytecode at a time within an interpreter.
This means:
- I/O-bound tasks benefit significantly from multithreading.
- CPU-intensive Python tasks generally don't benefit from multithreading.
- Multiprocessing is often better for CPU-intensive tasks.
Note: Python also supports free-threaded CPython builds, which can run Python threads in parallel without the traditional GIL.

'''
# Without Lock (Race Condition) :
import threading
import time

balance = 1000

def withdraw(name):
    global balance

    if balance >= 700:
        print(f"{name}: Checking balance = {balance}")

        time.sleep(1)  # Simulate processing time

        balance -= 700
        print(f"{name}: Withdrawal successful")

    else:
        print(f"{name}: Insufficient balance")


t1 = threading.Thread(target=withdraw, args=("Person 1",))
t2 = threading.Thread(target=withdraw, args=("Person 2",))

t1.start()
t2.start()

t1.join()
t2.join()

print("Final balance:", balance)



# To protect shared data, use a Lock.
balance = 1000

lock = threading.Lock()

def withdraw(name):
    global balance

    with lock:

        if balance >= 700:
            print(f"{name}: Checking balance = {balance}")

            time.sleep(1)

            balance -= 700
            print(f"{name}: Withdrawal successful")

        else:
            print(f"{name}: Insufficient balance")


t1 = threading.Thread(target=withdraw, args=("Person 1",))
t2 = threading.Thread(target=withdraw, args=("Person 2",))

t1.start()
t2.start()
t1.join()
t2.join()
print("Final balance:", balance)


'''
Important multithreading concepts
Race Condition - Multiple threads access shared data and cause unexpected results
Deadlock - Threads wait indefinitely for each other's locks
Mutex / Lock - Protects shared resources
Semaphore - Controls access to a limited resource
Event - Allows threads to communicate through signals
Daemon Thread - Background thread that doesn't prevent program shutdown
Thread Pool - Reuses a fixed number of worker threads

Takeaway:
A Lock is used in multithreading to protect shared resources.
It ensures that only one thread at a time executes a critical section, preventing race conditions and maintaining data consistency.

What should you learn next?
A good learning sequence is:
1. Python Thread and ThreadPoolExecutor.
2. GIL and how it works.
3. Locks, Semaphores and Events.
4. Race conditions and Deadlocks.
5. Producer-Consumer pattern using Queue.
6. Multithreading in real-world applications.

Recommendation: Learn ThreadPoolExecutor, Lock, and Queue thoroughly.
These are particularly useful when building Python backend applications, API integrations, and data-processing pipelines.

'''
