# Assignment 12 - Parallel File I/O

## 1. Main differences between executions

In Example 01, process 0 reads the file, sends data to other processes, collects the results and writes them to the output file.

In Example 02, each process reads its own part of the data and writes its results independently.

Example 03 is similar to Example 02, but the processes work together when writing data.

## 2. Differences between execution times

I used 12 processes and generated a file with 15 million records using file_generator.c.

| Measurement | Example 01 | Example 02 | Example 03 |
|---|---:|---:|---:|
| Read time | 70.6267 s | 8.6987 s | 7.2972 s |
| Compute time | 0.0185 s | 0.0285 s | 0.0238 s |
| Write time | 0.5435 s | 4.6927 s | 9.2782 s (max) |
| Total time | 76.3956 s | 13.8929 s | 14.0493 s |

From the results, we can see that Example 01 took much longer than the other two examples. Example 02 was the fastest. The biggest difference was in the reading time.

## 3. Why is Example 01 slower?

In the first example, process 0 has to read and write the data for all other processes. This takes more time because other processes have to wait.

Example 01 also uses MPI_Scatter to distribute data and MPI_Gather to collect results, which adds extra communication.

In Example 02 and Example 03, the I/O work is divided between processes.

Example 02 was around 5.5 times faster than Example 01.

## 4. Improvements in Example 03

Example 03 uses collective writing and MPI hints.

- collective_buffering - groups write operations if supported.
- cb_buffer_size - the requested buffer size is 16 MiB.
- cb_nodes - requests 4 aggregator processes in my experiment.
- romio_cb_write - requests collective buffering for writing.

The idea is to write larger groups of data instead of many smaller ones.

Example 02 uses MPI_File_write_at, where each process writes independently at a specific position in the file.

Example 03 uses MPI_File_set_view and MPI_File_write_all, allowing processes to coordinate their writing operations.

## 5. Comparison between Example 02 and Example 03

On my computer, Example 02 was slightly faster than Example 03. The difference was only 0.1564 seconds, which is around 1.1%.

This could be because Example 03 needs additional communication between processes. Since I used only one computer, collective writing did not give me better overall results.

The difference was small, so one test is not enough to conclude that Example 02 is always faster.

Example 03 could be more useful on larger clusters with parallel file systems, where coordinated writing can improve performance.
