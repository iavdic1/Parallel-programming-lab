
CXX = g++
CXXFLAGS = -O3 -std=c++17 -Wall -I. -ICL

all: babel_omp babel_ocl

babel_omp: main.cpp OMPStream.cpp
	$(CXX) $(CXXFLAGS) -DOMP -fopenmp main.cpp OMPStream.cpp -o babel_omp

babel_ocl: main.cpp OCLStream.cpp
	$(CXX) $(CXXFLAGS) -DOCL main.cpp OCLStream.cpp -lOpenCL -o babel_ocl

clean:
	rm -f babel_omp babel_ocl

.PHONY: all clean
