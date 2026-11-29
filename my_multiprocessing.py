import multiprocessing as mp

def calc_square(nums: list[int], out_q: mp.Queue) -> None:
    out_q.put(sum(x * x for x in nums))

if __name__ == "__main__":
    q: mp.Queue = mp.Queue()
    p = mp.Process(target=calc_square, args=([1, 2, 3, 4], q))
    p.start()
    print(q.get())
    p.join()