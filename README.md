# Assignment 13 - Map Reduce

## 1. Running the examples

I ran [Example 01](Screenshots/example01_sequential.webp) and [Example 02](Screenshots/example02_8_processes.webp) on my laptop using the same 2,808 text files.

## 2. Difference between the two versions

In Example 01, one process reads all the files and counts the words.

In Example 02, each MPI process counts the words in its assigned files (map). Process 0 then combines the counts for each word (reduce).

## 3. Execution times

| Run | Time | Speedup |
|---|---:|---:|
| Sequential | 176.00 s | 1.00x |
| [2 processes](Screenshots/example02_2_processes.webp) | 91.27 s | 1.93x |
| [4 processes](Screenshots/example02_4_processes.webp) | 47.64 s | 3.69x |
| [8 processes](Screenshots/example02_8_processes.webp) | 48.82 s | 3.61x |
| [12 processes](Screenshots/example02_12_processes.webp) | 66.11 s | 2.66x |

I ran each test once. On my laptop, 4 processes gave the best result. Using more processes took slightly longer, possibly because of the extra communication between processes.

## 4. Word counts

[All five runs](Screenshots/all_results.webp) processed 197,572,278 words and found 9,631,226 unique words. The top 20 words were the same in every run.

## 5. Hash table vs. sorting

I tested the grouping step separately in Python using one million tokens.

- Hash table: 0.136302 s
- Sorting and grouping: 0.661376 s

Both methods gave me [the same counts](Screenshots/sorting_comparison.webp), but sorting and grouping took about 4.85 times as long. I did not modify the MPI program for this test.
