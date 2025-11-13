import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return

    it = iter(data)
    n = int(next(it))

    movies = []
    for _ in range(n):
        a = int(next(it))
        b = int(next(it))
        movies.append((a, b))

    movies.sort(key=lambda x: x[1])

    count = 0
    last_end = -1

    for start, end in movies:
        if start >= last_end:
            count += 1
            last_end = end

    print(count)

if __name__ == "__main__":
    main()