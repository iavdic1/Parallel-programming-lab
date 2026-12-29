from pathlib import Path
from collections import Counter
from itertools import islice, groupby
from time import perf_counter
import re

def tokens():
    for file in sorted(Path("dataset/D1.7GB").glob("*.txt")):
        with file.open("rb") as f:
            for line in f:
                yield from re.findall(rb"[a-z0-9]+", line.lower())

words = list(islice(tokens(), 1000000))

start = perf_counter()
hash_counts = Counter(words)
hash_time = perf_counter() - start

start = perf_counter()
sort_counts = {
    word: sum(1 for _ in group)
    for word, group in groupby(sorted(words))
}
sort_time = perf_counter() - start

print("Words tested:", len(words))
print("Hash table time:", round(hash_time, 6), "seconds")
print("Sorting time:", round(sort_time, 6), "seconds")
print("Results identical:", hash_counts == sort_counts)
