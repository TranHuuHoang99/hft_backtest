import threading

lock = threading.Lock()
counter = 0

def worker(n: int) -> None:
    global counter
    for _ in range(n):
        with lock:
            counter += 1

threads = [threading.Thread(target=worker, args=(1000,), daemon=True) for _ in range(4)]
for t in threads:
    t.start()
for t in threads:
    t.join()

print(counter)