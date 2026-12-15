# Lab 11 – Slurm Batch Scheduler

## System Information
I used Debian 13 on the university computer.

- Hostname: lab128-7e-49-7a
- CPU: 2 cores, 4 threads
- RAM: 7832 MB
- Slurm: 24.11.5

I checked the hardware using `sudo slurmd -C` and used these values in `slurm.conf`. I configured 4 CPUs and 7800 MB RAM. Slurm and MUNGE were running, and `sinfo` showed the node as idle.

## 1. compute.sh

I used 1 node and 4 tasks because my computer has 4 logical CPUs. The time limit was 5 minutes.

I submitted the script 4 times using `sbatch`. Only one job ran at a time, while the others waited for resources or priority.

Using `top`, I could see the `bc` processes using the CPU.

![Compute test](ass11_top.png)

## 2. overload.sh

I changed the example from 16 to 4 CPU workers because my computer supports 4 logical CPUs.

I submitted the script 4 times. Slurm ran one job while the others waited.

The `top` command showed 4 stress processes and high CPU usage.

![Overload test](ass11_top2.png)

## 3. Running Without Slurm

I tested two stress commands at the same time, each using 4 CPU workers.

This created 8 processes competing for only 4 logical CPUs.

Without Slurm, both commands could run together, but Linux had to share CPU time between them. With Slurm, the jobs were queued based on available resources.

Both 120-second tests completed successfully.

![Without Slurm](ass11_top4.png)

## 4. Interactive Allocation – salloc

I used:

    salloc -N 1 -n 1 -t 00:05:00

Slurm allocated 1 node and 1 CPU (Job 9).

Then I tested:

    srun -n 1 stress --cpu 2 --timeout 20s
    srun -n 1 stress --cpu 4 --timeout 20s

Both tests finished successfully in 20 seconds.

Even though I started 2 and 4 stress workers, Slurm still reported only 1 allocated CPU. More workers do not mean more allocated CPUs.

I finished the allocation using `exit`.

## Conclusion

Slurm helps manage CPU resources by scheduling jobs instead of letting every job use the resources at the same time.

## Additional Screenshots

### compute.sh – squeue
![Compute queue](ass11_1.png)

### overload.sh – squeue
![Overload queue](ass11_2.png)

### Additional CPU Monitoring
![CPU monitoring](ass11_top3.png)
