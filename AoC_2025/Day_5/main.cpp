#include <fstream>
#include <iostream>
#include <string>
#include <vector>
#include <algorithm>

int main() {
	std::ifstream fin("day5_2.in");
	if (!fin) {
		std::cerr << "Failed to open input file\n";
		return 1;
	}

	// Read input as intervals (start,end) using 64-bit integers.
	std::vector<std::pair<long long, long long>> intervals;
	std::string line;
	while (std::getline(fin, line)) {
		if (line.empty())
			continue;
		auto minus = line.find('-');
		if (minus == std::string::npos)
			continue;
		long long start = 0, end = 0;
		try {
			start = std::stoll(line.substr(0, minus));
			end = std::stoll(line.substr(minus + 1));
		} catch (...) {
			continue; // skip malformed lines
		}
		if (end < start) std::swap(start, end);
		intervals.emplace_back(start, end);
	}

	if (intervals.empty()) {
		std::cout << 0 << '\n';
		return 0;
	}

	// Sort intervals by start, then merge overlapping/adjacent intervals.
	std::sort(intervals.begin(), intervals.end());
	unsigned long long total = 0;
	long long cur_s = intervals[0].first;
	long long cur_e = intervals[0].second;

	for (size_t i = 1; i < intervals.size(); ++i) {
		auto s = intervals[i].first;
		auto e = intervals[i].second;
		if (s <= cur_e + 1) {
			// overlap or adjacent -> extend current interval
			if (e > cur_e) cur_e = e;
		} else {
			// disjoint -> add length of current and start new
			total += static_cast<unsigned long long>(cur_e - cur_s + 1);
			cur_s = s;
			cur_e = e;
		}
	}
	// add last interval length
	total += static_cast<unsigned long long>(cur_e - cur_s + 1);

	std::cout << total << std::endl;
	return 0;
}