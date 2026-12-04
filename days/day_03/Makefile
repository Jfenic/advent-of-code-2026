CXX := g++
CXXFLAGS := -std=c++20 -O2 -Wall -Wextra -pedantic

.PHONY: all run test clean

all: solution test_solution

solution: solution.cpp
	$(CXX) $(CXXFLAGS) $< -o $@

test_solution: test_solution.cpp solution.cpp
	$(CXX) $(CXXFLAGS) -DUNIT_TEST $< -o $@

run: solution
	./solution

test: test_solution
	./test_solution

clean:
	rm -f solution test_solution
