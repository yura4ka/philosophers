import threading
import random
import time

N = 5

forks = [threading.Semaphore(1) for _ in range(N)]
mutex = threading.Lock()


def philosopher(i):
    left = i
    right = (i + 1) % N

    while True:
        think_time = random.uniform(0.5, 2)
        print(f"{i} thinking for {think_time:.2f}s")
        time.sleep(think_time)

        with mutex:
            left_acquired = forks[left].acquire(blocking=False)
            if not left_acquired:
                continue

            right_acquired = forks[right].acquire(blocking=False)
            if not right_acquired:
                forks[left].release()
                continue

        print(f"! {i} starts eating !")
        eat_time = random.uniform(0.5, 2)
        time.sleep(eat_time)
        print(f"{i} finished eating")

        forks[left].release()
        forks[right].release()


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
