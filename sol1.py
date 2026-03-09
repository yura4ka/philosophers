import threading
import random
import time

N = 5

room = threading.Semaphore(N - 1)
forks = [threading.Semaphore(1) for _ in range(N)]


def philosopher(i):
    left = i
    right = (i + 1) % N

    while True:
        think_time = random.uniform(0.5, 2)
        print(f"{i} thinking for {think_time:.2f}s")
        time.sleep(think_time)

        room.acquire()
        forks[left].acquire()
        forks[right].acquire()

        print(f"! {i} starts eating !")
        eat_time = random.uniform(0.5, 2)
        time.sleep(eat_time)
        print(f"{i} finished eating")

        forks[left].release()
        forks[right].release()
        room.release()


def main():
    threads = [
        threading.Thread(target=philosopher, args=(i,), daemon=True) for i in range(N)
    ]

    for t in threads:
        t.start()

    for t in threads:
        t.join()


if __name__ == "__main__":
    main()
