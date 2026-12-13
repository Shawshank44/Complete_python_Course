'''
Multiprocessing in Python
Multiprocessing in Python allows you to execute multiple processes simultaneously, using multiple CPU cores to perform tasks in parallel.

It is particularly useful for CPU-intensive tasks such as:
- Large mathematical calculations
- Image and video processing
- Data processing
- Machine learning computations
- Large-scale file processing

1. What is multiprocessing?
Python normally executes code in a single process.
With multiprocessing, you can create multiple independent processes, each with its own Python interpreter and memory space.

'''
import multiprocessing
import os
import requests


def worker():
	print("Process ID:", os.getpid())

if __name__ == "__main__":
	p1 = multiprocessing.Process(target=worker)
	p2 = multiprocessing.Process(target=worker)

	p1.start()
	p2.start()

	p1.join()
	p2.join()

	print("All processes completed")


'''
Explanation:

Process() - Creates a new process
start() - Starts process execution
join() - Waits for process to finish
os.getpid() - Returns process ID

The two processes execute independently.

'''

# Multiprocessing using Pool - Pool is useful when you need to execute the same function on multiple inputs.
def square(n):
    return n * n

if __name__ == "__main__":
    numbers = [1, 2, 3, 4, 5]
    with multiprocessing.Pool(processes=3) as pool:
        result = pool.map(square, numbers)
    print(result)

'''
Here:
- Pool(processes=3) creates three worker processes.
- map() distributes tasks among workers.
- Results are returned in the original input order.
- with automatically manages the pool lifecycle.

Important multiprocessing methods
Process() - Creates an individual process
Pool() - Creates a pool of workers
map() - Executes a function over multiple inputs
apply() - Executes a function with one input
apply_async() - Executes asynchronously
map_async() - Asynchronous version of map
starmap() - Passes multiple arguments to a function
join() - Waits for process completion
terminate() - Terminates a process

'''

# Sharing data between processes
# Since processes have separate memory spaces, they cannot automatically share normal Python variables.
# Python provides Queue for communication.
def worker(q):
    q.put("Hello from child process")

if __name__ == "__main__":
    q = multiprocessing.Queue()
    p = multiprocessing.Process(target=worker, args=(q,))
    p.start()
    result = q.get()
    p.join()
    print(result)

'''
Other mechanisms include:
- Queue
- Pipe
- Lock
- Manager
- Shared memory
- Semaphore

'''

# Real-world example: Parallel data processing (file downloader):
def downloadfile(url, name):
	print(f"started downloading")
	response = requests.get(url)
	open(f"images/file{name}.jpg",'wb').write(response.content)
	print(f"Finished downloading")

if __name__ == "__main__":
	url = "https://picsum.photos/2000/3000"
	props = []
	for i in range(10):
		p = multiprocessing.Process(target=downloadfile, args=[url,i])
		p.start()
		props.append(p)

	for p in props:
		p.join()


'''
Important interview questions
1. What is multiprocessing in Python?
2. What is the difference between multiprocessing and multithreading?
3. What is the Global Interpreter Lock (GIL)?
4. What is the difference between Process and Pool?
5. What is the difference between map() and apply()?
6. How do processes communicate with each other?
7. What is a multiprocessing Queue?
8. What is the purpose of join()?
9. What happens if we don't call join()?
10. What is the difference between synchronous and asynchronous execution?
11. What are process locks and why are they needed?
12. What are spawn, fork, and forkserver?

Important: Always use the if __name__ == "__main__": guard when creating processes in scripts,
particularly on Windows and with the spawn start method.

'''
