Assignment 10 - Directive-based GPU Programming & GPU Languages

For this assignment, I tried to run four different programming models: OpenMP, OpenACC, OpenCL and CUDA. I used the examples from the professor's week-10 GitHub folder and tested them on the lab computer.

First, I worked with OpenMP. I compiled the StreamTriad_par1.c file using GCC and the -fopenmp option. The program compiled successfully, but when I first tried to run it, I got a segmentation fault. I checked the stack memory limit and it was 8192 KB. After using ulimit -s unlimited, the program worked.

The average runtime for OpenMP was 0.044239 seconds.

Next, I tested OpenACC. I compiled the example with the -fopenacc option and it ran without errors.

The average runtime for OpenACC was 0.046330 seconds.

OpenMP was slightly faster than OpenACC in my tests, but both programs worked on the CPU.

After that, I tried OpenCL. The program compiled after I corrected a typing mistake in timer.h. However, when I ran it, I got an error saying that the requested device type was not found.

The lab computer has an Intel Core i3-2120 processor and an older Intel integrated GPU. The available OpenCL runtime only detected the CPU through PoCL, while this example requested a GPU. Because of that, the program couldn't create the OpenCL context and run the benchmark.

I also checked CUDA by running nvcc --version, but the terminal returned command not found. The computer doesn't have an NVIDIA GPU or an available CUDA compiler, so I couldn't run the CUDA example.

When it comes to portability, OpenMP and OpenACC are easier to use because they work with compiler directives added to normal C code. Both examples could run on the CPU on this computer.

OpenCL is more portable across different hardware because it can support CPUs and GPUs from different manufacturers, but it still needs a compatible runtime and the correct device selection.

CUDA is mainly used with NVIDIA GPUs, so it is less portable to hardware from other manufacturers.

In the end, I successfully ran the OpenMP and OpenACC examples. OpenCL and CUDA couldn't run because of the hardware and software limitations of the lab computer. I saved screenshots of the successful results and the errors to show what happened during testing.


OpenMP result:

![OpenMP](screenshots/openmp.png)

OpenACC result:

![OpenACC](screenshots/openacc.png)

OpenCL error:

![OpenCL](screenshots/neradiopencl.png)

CUDA error:

![CUDA](screenshots/cudanijedostupan.png)
