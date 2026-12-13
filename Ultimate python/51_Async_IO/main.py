'''
Async I/O in Python
Async I/O (Asynchronous Input/Output) in Python allows your program to handle multiple I/O operations concurrently without blocking while waiting for operations such as:
- API requests
- Database queries
- Reading and writing files
- Network communication
- WebSocket connections
- Calling external services
Python provides the asyncio library to implement asynchronous programming.

'''

# Synchronous vs asynchronous programming
# a) Synchronous execution - A task must finish before the next task starts.
import time
import asyncio
import aiohttp

def task(name):
    print(f"Starting {name}")
    time.sleep(2)
    print(f"Finished {name}")
task("A")
task("B")
task("C")

# Asynchronous execution - Tasks can pause while waiting for I/O, allowing other tasks to run.
async def task(name):
    print(f"Starting {name}")
    await asyncio.sleep(2)
    print(f"Finished {name}")


async def main():
    await asyncio.gather(
        task("A"),
        task("B"),
        task("C")
		)

asyncio.run(main())


'''
Understanding important keywords
There are three important concepts in Python async programming.
async - Defines a coroutine function
await - Suspends a coroutine while waiting for an operation
asyncio - Python library for asynchronous programming

'''

# asyncio.gather() - Used to execute multiple coroutines concurrently and collect their results.
async def fetch_user():
    await asyncio.sleep(2)
    return "User data"

async def fetch_orders():
    await asyncio.sleep(3)
    return "Order data"

async def main():
    results = await asyncio.gather(
        fetch_user(),
        fetch_orders()
    )
    print(results)

asyncio.run(main())


# asyncio.create_task() - Creates and schedules a coroutine as a task.
async def download():
    print("Downloading...")
    await asyncio.sleep(3)
    print("Download completed")

async def main():
    task = asyncio.create_task(download())
    print("Doing other work...")
    await task

asyncio.run(main())

# Real-world example: Concurrent API calls - Imagine you need to fetch information from three APIs.
async def fetch(session, URL):
    async with session.get(URL) as response:
        return await response.json()

async def main():
    urls = [
        "https://jsonplaceholder.typicode.com/users",
        "https://jsonplaceholder.typicode.com/posts",
        "https://jsonplaceholder.typicode.com/comments"
    ]
    async with aiohttp.ClientSession() as session:
        results = await asyncio.gather(
            *(fetch(session, url) for url in urls)
				)
        for result in results:
            print(len(result))

asyncio.run(main())


'''
mportant concepts to understand
Coroutine - Asynchronous function
Event loop - Schedules and executes coroutines
Task - Schedules a coroutine for execution
Future - Represents a result that may become available later
asyncio.gather() - Runs multiple awaitables concurrently
asyncio.create_task() - Schedules a coroutine
asyncio.sleep() - Non-blocking sleep
asyncio.wait() - Waits for multiple tasks
asyncio.Semaphore - Limits concurrent operations
asyncio.Lock - Synchronizes access to shared resources


When should you use Async I/O?
Use case - Async I/O suitability
Calling 100 APIs - Excellent
Database queries - Excellent
Web scraping - Excellent
WebSocket servers - Excellent
CPU-intensive calculations - Not ideal
Machine learning model training - Not ideal

Important: Async I/O is primarily about concurrency, not parallel CPU execution.
It generally uses a single event-loop thread.
For CPU-intensive work, multiprocessing or other parallel execution approaches are more appropriate.

Recommendation:
Learn async Python in this order: async/await → event loop → tasks → gather → semaphores → async HTTP requests → async database access → error handling and cancellation.

'''
