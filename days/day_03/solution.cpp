#include <algorithm>
#include <chrono>
#include <cstddef>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

struct NotImplementedError : std::logic_error {
  NotImplementedError() : std::logic_error("Not implemented yet") {}
};

std::vector<std::string> read_input(const std::string &filename = "input.txt") {
  std::ifstream file(filename);
  if (!file.is_open()) {
    const auto fallback = std::filesystem::path("days/day_03") / filename;
    file.open(fallback);
  }
  if (!file.is_open()) {
    throw std::runtime_error("Could not open input file: " + filename);
  }

  std::vector<std::string> lines;
  std::string line;
  while (std::getline(file, line)) {
    if (!line.empty() && line.back() == '\r') {
      line.pop_back();
    }
    lines.push_back(std::move(line));
  }
  return lines;
}

using Data = std::vector<std::string>;

Data parse(const std::vector<std::string> &lines) { return lines; }

long long part1(const Data &data) {
  if (data.empty())
    return 0;

  const auto rows = data.size();
  const auto cols = data.front().size();
  constexpr char key = '#';

  long long result = 0;

  for (std::size_t i = 0; i < rows; ++i) {
    for (std::size_t j = 0; j < cols; ++j) {

      if (data[i][j] != key)
        continue;

      for (std::size_t z = 1; i + z < rows && j + z < cols; ++z) {

        if (data[i + z][j] == key && data[i][j + z] == key &&
            data[i + z][j + z] == key) {
          ++result;
        }
      }
    }
  }
  return result;
}

struct Movement {
  int row;
  int col;
};

bool check_triangles(const Data &data, int row, int col,
                     const Movement &movement) {
  constexpr char key = '#';

  const int rows = static_cast<int>(data.size());
  const int cols = static_cast<int>(data.front().size());

  // Third key relative to the first
  const int row3 = row + movement.col;
  const int col3 = col - movement.row;

  if (row3 < 0 || row3 >= rows || col3 < 0 || col3 >= cols)
    return false;

  if (data[row3][col3] != key)
    return false;

  // Fourth key relative to the third
  const int row4 = row3 + movement.row;
  const int col4 = col3 + movement.col;

  if (row4 < 0 || row4 >= rows || col4 < 0 || col4 >= cols)
    return false;

  return data[row4][col4] == key;
}

long long part2(const Data &data) {
  if (data.empty())
    return 0;

  const auto rows = data.size();
  const auto cols = data.front().size();
  constexpr char key = '#';
  long long result = 0;

  for (std::size_t i = 0; i < rows; ++i) {
    for (std::size_t j = 0; j < cols; ++j) {
      if (data[i][j] != key)
        continue;

      for (std::size_t c = i + 1; c < rows; c++) {
        for (std::size_t r = j + 1; r < cols; r++) {
          if (data[c][r] == key) {
            const Movement movement{static_cast<int>(c - i),
                                    static_cast<int>(r - j)};

            if (check_triangles(data, static_cast<int>(i), static_cast<int>(j),
                                movement))
              ++result;
          }
        }
      }
    }
  }

  return result + part1(data);
}

#ifndef UNIT_TEST
int main() {
  const auto raw = read_input();
  const auto data = parse(raw);

  auto run_part = [&](const char *label, auto fn) {
    const auto start = std::chrono::steady_clock::now();
    try {
      const auto result = fn(data);
      const auto end = std::chrono::steady_clock::now();
      const double elapsed_ms =
          std::chrono::duration<double, std::milli>(end - start).count();
      std::cout << label << ": " << result << " (" << elapsed_ms << " ms)\n";
    } catch (const NotImplementedError &) {
      std::cout << label << ": pending\n";
    }
  };

  run_part("Part 1", part1);
  run_part("Part 2", part2);

  return 0;
}
#endif
