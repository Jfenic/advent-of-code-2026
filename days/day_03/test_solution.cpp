#include <cassert>
#include <iostream>

#include "solution.cpp"

int main() {
    const auto raw = read_input("example.txt");
    const auto data = parse(raw);

    try {
        const auto p1 = part1(data);
        // assert(p1 == 0);
        std::cout << "Part 1 example: " << p1 << " (add assert to verify)\n";
    } catch (const NotImplementedError&) {
        std::cout << "Part 1 test: skipped (not implemented)\n";
    }

    try {
        const auto p2 = part2(data);
        // assert(p2 == 0);
        std::cout << "Part 2 example: " << p2 << " (add assert to verify)\n";
    } catch (const NotImplementedError&) {
        std::cout << "Part 2 test: skipped (not implemented)\n";
    }

    return 0;
}
