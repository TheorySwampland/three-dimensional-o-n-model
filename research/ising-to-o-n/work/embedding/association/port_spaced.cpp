// Integer walk counts for port-spaced.md.  Called by port_spaced.py.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <vector>

using Count = std::uint64_t;
using Row = std::array<Count, 6>;
constexpr int gap = 5;
constexpr int opposite(int q) { return (q + 3) % 6; }
constexpr bool has(int mask, int q) { return (mask >> q) & 1; }

template<int r> struct Box {
    static constexpr int L = 2 * r + 3;
    static constexpr int size = L * L * L;
    static constexpr int root = size / 2;
    static constexpr int step[6] = {1, L, L*L, -1, -L, -L*L};
    static int point(int x, int y, int z) { return root + x + L*y + L*L*z; }
};

namespace ret {
constexpr int length = 14;
using B = Box<length / 2>;
using Table = std::array<Count, length + 1>;
struct Site {
    int point;
    bool next[6];
};
std::vector<Site> layer[length + 1][length + 1];
std::array<Row, B::size> values;
std::array<bool, B::size> hole;

// Only states occurring on an m-step walk from zero back to zero are read.
void prepare() {
    for (int m = 2; m <= length; m += 2) {
        for (int k = 1; k <= m; ++k) {
            int a = std::min(k, m-k);
            for (int x = -a; x <= a; ++x)
            for (int y = -a; y <= a; ++y)
            for (int z = -a; z <= a; ++z) {
                int d = std::abs(x) + std::abs(y) + std::abs(z);
                if (d > a || (k-d)%2) continue;
                Site site;
                site.point = B::point(x,y,z);
                int coord[] = {x,y,z};
                for (int q = 0; q < 6; ++q) {
                    int sign = q < 3 ? 1 : -1;
                    site.next[q] = (d < k || sign * coord[q%3] < 0);
                }
                layer[m][k].push_back(site);
            }
        }
    }
}

// Each selected missing site covers at most two neighbors of the root.
using Cover = std::set<int>;
void generate_cover(int need, const Cover& chosen, std::set<Cover>& output) {
    if (!need) {
        output.insert(chosen);
        return;
    }
    int q = 0;
    while (!has(need,q)) ++q;
    for (int j = 0; j < 6; ++j) if (j != opposite(q)) {
        Cover next = chosen;
        next.insert(B::root + B::step[q] + B::step[j]);
        generate_cover(need & ~((1 << q) | (1 << j)), next, output);
    }
}

Count walk(int mask, int radius, int exceptional, int m) {
    for (int q = 0; q < 6; ++q) values[B::root][q] = has(mask,q);
    for (int k = 1; k <= m; ++k) {
        const int a = std::min(k, m-k);
        for (const Site& site : layer[m][k]) {
            const int x = site.point;
            auto& row = values[x];
            if (hole[x]) {
                row.fill(0);
                continue;
            }
            Row b{};
            Count sum = 0;
            for (int q = 0; q < 6; ++q) {
                if (!site.next[q] || (x == B::root && !has(mask,q))) continue;
                b[q] = values[x + B::step[q]][opposite(q)];
                sum += b[q];
            }
            if (x == B::root) {
                for (int q = 0; q < 6; ++q) row[q] = has(mask,q) ? sum : 0;
            } else if (x == exceptional || a > radius) {
                row.fill(sum);
            } else {
                for (int p = 0; p < 6; ++p) {
                    Count least = b[opposite(p)];
                    for (int q = 0; q < 6; ++q)
                        if (q != p) least = std::min(least, b[q]);
                    row[p] = sum - least;
                }
            }
        }
    }
    return values[B::root][0];  // all test masks contain direction zero
}

void count(int label) {
    int mask = std::abs(label);
    bool small = (mask == 7 || mask == 11);
    int radius = small ? 0 : (label < 0 ? gap - 1 : (gap - 1) / 2);
    int search = label < 0 ? 0 : radius;
    Table upper{};
    for (int x = -search; x <= search; ++x)
    for (int y = -search; y <= search; ++y)
    for (int z = -search; z <= search; ++z) {
        if (std::abs(x) + std::abs(y) + std::abs(z) > search) continue;
        int exceptional = B::point(x,y,z);  // root means no exception
        int need = small ? 0 : mask;
        for (int q = 0; q < 6; ++q)
            if (exceptional == B::root + B::step[q]) need &= ~(1 << q);
        std::set<Cover> covers;
        generate_cover(need, {}, covers);
        for (const auto& cover : covers) {
            hole.fill(false);
            if (!small) for (int q = 0; q < 6; ++q)
                hole[B::root + B::step[q]] = !has(mask,q);
            for (int site : cover) hole[site] = true;
            bool valid = !hole[exceptional];
            if (exceptional != B::root)
                for (int step : B::step) if (hole[exceptional + step]) valid = false;
            if (!valid) continue;
            for (int m = 2; m <= length; m += 2)
                upper[m] = std::max(upper[m], walk(mask,radius,exceptional,m));
        }
    }
    std::cout << "ret " << label;
    for (int m = 2; m <= length; m += 2) std::cout << ' ' << upper[m];
    std::cout << '\n';
}
} // namespace ret

namespace cycle {
constexpr int length = 22;
using B = Box<length>;
using State = std::array<Row, gap>;
void count(int label) {
    const int mask = std::abs(label);
    int degree = 0;
    std::vector<State> values(B::size);
    for (int q = 0; q < 6; ++q) if (has(mask,q)) {
        ++degree;
        for (auto& row : values[B::root]) row[q] = 1;
    }
    Count maximum = 0;
    for (int k = 1; k <= length; ++k) {
        if (k % 2 == 0) {
            int wait = label < 0 ? gap - 1 : 0;
            std::cout << "cyc " << label << ' ' << k;
            for (int q = 0; q < 6; ++q) if (has(mask,q)) {
                Count n = values[B::root + B::step[q]][wait][opposite(q)];
                if (k == 2) n = 0;
                if (k == 4) n = degree - 1 - has(mask, opposite(q));
                std::cout << ' ' << n;
            }
            std::cout << '\n';
        }
        for (int x = -k; x <= k; ++x)
        for (int y = -k; y <= k; ++y)
        for (int z = -k; z <= k; ++z) {
            int d = std::abs(x) + std::abs(y) + std::abs(z);
            if (d > k || (k-d)%2) continue;
            int site = B::point(x,y,z);
            auto& state = values[site];
            if (site == B::root) {
                state = {};
                continue;
            }
            for (int wait = 0; wait < gap; ++wait) {
                int next = std::max(0, wait - 1);
                for (int p = 0; p < 6; ++p) {
                    Count sum = 0, least = ~Count(0), high = 0;
                    for (int q = 0; q < 6; ++q) if (q != p) {
                        auto& neighbor = values[site + B::step[q]];
                        Count b = neighbor[next][opposite(q)];
                        sum += b;
                        least = std::min(least,b);
                        high += neighbor[gap-1][opposite(q)];
                    }
                    Count best = sum - least;
                    if (!wait && (label > 0 || k >= gap)) best = std::max(best,high);
                    state[wait][p] = best;
                    if (k == length && wait == 0) maximum = std::max(maximum,best);
                }
            }
        }
    }
    std::cout << "max " << label << ' ' << maximum << '\n';
}
} // namespace cycle

int main() {
    ret::prepare();
    for (int label : {-63, -31, 31, 15, 27, 7, 11}) ret::count(label);
    for (int label : {-63, -31, 31, 15, 27}) cycle::count(label);
}
