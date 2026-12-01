Assignment 9 - GPU Programming

In this assignment I used Babel STREAM to test memory performance with OpenMP and OpenCL. I took the code from the professor's GitHub repository and worked on it in CLion.

First I created a new project and copied all the files I needed. I also made a Makefile so I could compile both versions from the terminal.

I started by checking if g++ and OpenMP were installed. Everything was working, so I compiled the OpenMP version and ran the test. After that I saved the output in omp_results.txt.

Then I tried OpenCL, but at first it wasn't working because clinfo showed 0 platforms. I checked the installed packages and found out that I needed an OpenCL runtime. I installed PoCL and the OpenCL development packages, and after that clinfo showed one available platform.

The problem was that OpenCL detected the Intel Core i3-2120 CPU and not the integrated GPU. I still managed to compile and run the OpenCL version and saved the output in ocl_results.txt.

I used these commands to compile and run the programs:

make babel_omp
./babel_omp | tee omp_results.txt

make babel_ocl
./babel_ocl --list
./babel_ocl | tee ocl_results.txt

Both tests ran 100 times using double precision, with around 805 MB of data.

For OpenMP I got these results:

Copy: 11981.250 MB/s
Mul: 11954.923 MB/s
Add: 13298.483 MB/s
Triad: 13284.454 MB/s
Dot: 18506.116 MB/s

For OpenCL I got:

Copy: 12004.931 MB/s
Mul: 12105.806 MB/s
Add: 13442.002 MB/s
Triad: 13372.678 MB/s
Dot: 1028.383 MB/s

When I compared the results, I noticed that OpenMP and OpenCL were pretty close in most operations. OpenCL was a little faster in Copy, Mul, Add and Triad, but OpenMP was much faster in Dot.

Since OpenCL was using the CPU through PoCL, this wasn't a real CPU and GPU comparison. Both tests were actually running on the same processor.

I also checked CUDA by typing nvcc --version, but the terminal showed command not found. The computer only has an older Intel integrated graphics card and no NVIDIA GPU, so I couldn't run the CUDA version.

I also looked at the difference between gaming GPUs and AI GPUs. Gaming GPUs are mainly made for games and graphics, but they can also be used for AI tasks. AI GPUs are more focused on working with larger AI models and usually have more memory and features for these tasks.

For Ollama, GPU memory is important because larger models need more memory to run. For example, an RTX 5090 with 32 GB of VRAM could run many quantized models locally, depending on their size. Some larger models would still need more memory.

I couldn't try Ollama on a dedicated GPU because the lab computer didn't have one.

In the end, I managed to run both OpenMP and OpenCL and save the results. The main limitation was the hardware, because I couldn't test OpenCL on the integrated GPU or run CUDA. I saved all the results in omp_results.txt, ocl_results.txt and results.txt.