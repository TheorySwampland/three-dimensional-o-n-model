// 编译与读取方式见 bond.md。
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

struct Random {
    std::uint64_t state;
    double draw() {
        auto n = (state += 0x9e3779b97f4a7c15ULL);
        n = (n ^ (n >> 30)) * 0xbf58476d1ce4e5b9ULL;
        n = (n ^ (n >> 27)) * 0x94d049bb133111ebULL;
        return ((n ^ (n >> 31)) >> 11) * 0x1p-53;
    }
};

// 只跟踪第一坐标。offset[i] 是 i 相对于其上级的展开坐标增量。
struct Component {
    std::vector<int> parent, offset;
    explicit Component(int size) : parent(size), offset(size) {}
    void clear() {
        std::fill(parent.begin(), parent.end(), -1);
        std::fill(offset.begin(), offset.end(), 0);
    }
    int root(int i) {
        if (parent[i] < 0) return i;
        const int j = parent[i], u = root(j);
        offset[i] += offset[j];
        return parent[i] = u;
    }
    bool join(int i, int j, int step) {
        int u = root(i), v = root(j), delta = offset[i] + step - offset[j];
        if (u == v) return delta != 0;
        if (parent[u] > parent[v]) {
            std::swap(u, v);
            delta = -delta;
        }
        parent[u] += parent[v];
        parent[v] = u;
        offset[v] = delta;
        return false;
    }
    int largest() const {
        return -*std::min_element(parent.begin(), parent.end());
    }
};

double bessel(int order, double beta) {
    double term = 1;
    for (int k = 1; k <= order; ++k) term *= 0.5 * beta / k;
    double sum = term;
    for (int k = 1; k <= 24; ++k) {
        term *= 0.25 * beta * beta / (k * (k + order));
        sum += term;
    }
    return sum;
}

int main(int argc, char **argv) {
    if (argc != 7 && argc != 8) {
        std::cerr << "bond beta L warmup samples stride seed [copies]\n";
        return 1;
    }
    const int copies = argc == 8 ? std::stoi(argv[7]) : 1;
    if (copies != 1 && copies != 2) return 1;
    const double beta = std::stod(argv[1]);
    const int side = std::stoi(argv[2]), warm = std::stoi(argv[3]);
    const int count = std::stoi(argv[4]), stride = std::stoi(argv[5]);
    const std::uint64_t seed = std::stoull(argv[6]);
    if (!(beta > 0 && beta <= 1) || side < 4 || side > 256 ||
        warm < 0 || count <= 0 || stride <= 0) return 1;
    const int size = side * side * side;
    std::array<double, 32> weight{};
    for (int k = 0; k < int(weight.size()); ++k) weight[k] = bessel(k, beta);
    std::vector<std::array<int, 6>> neighbor(size), edge(size);
    for (int i = 0; i < size; ++i) {
        int step = 1;
        for (int a = 0; a < 3; ++a) {
            const int pos = (i / step) % side;
            neighbor[i][2*a] = i + step * (pos == side-1 ? 1-side : 1);
            neighbor[i][2*a+1] = i + step * (pos == 0 ? side-1 : -1);
            edge[i][2*a] = i * 3 + a;
            edge[i][2*a+1] = neighbor[i][2*a+1] * 3 + a;
            step *= side;
        }
    }
    Random move{seed}, fill{seed ^ 0x6a09e667f3bcc909ULL};
    std::vector<int> current(3 * size, 0), other(3 * size, 0);
    auto excursion = [&]() {
        const int x = int(size * move.draw());
        int i = x;
        long long steps = 0;
        do {
            const int a = int(6 * move.draw()), e = edge[i][a];
            const int old = current[e], q = old + (a % 2 ? 1 : -1);
            if (std::abs(q) >= int(weight.size())) throw std::overflow_error("current");
            if (std::abs(q) < std::abs(old) ||
                move.draw() < weight[std::abs(q)] / weight[std::abs(old)]) {
                current[e] = q;
                i = neighbor[i][a];
            }
            ++steps;
        } while (i != x);
        return steps;
    };
    auto update = [&]() {
        long long length = excursion();
        if (copies == 2) {
            current.swap(other);
            length += excursion();
            current.swap(other);
        }
        return length;
    };
    for (int k = 0; k < warm; ++k) update();

    const std::array<double, 5> opening = copies == 1
        ? std::array<double, 5>{0., 1.-1./weight[0], 0.15, 0.18, weight[1]/weight[0]}
        : std::array<double, 5>{0., 0.03, 0.05, 0.075, 1.-1./(weight[0]*weight[0])};
    std::array<double, 5> wrap{}, largest{};
    long long steps = 0, occupied = 0;
    std::vector<int> active;
    Component cluster(size);
    for (int k = 0; k < count; ++k) {
        for (int w = 0; w < stride; ++w) steps += update();
        for (int i = 0; i < size; ++i) {
            int divergence = 0;
            for (int a = 0; a < 6; ++a)
                divergence += (a % 2 ? -1 : 1) * current[edge[i][a]];
            if (divergence != 0) throw std::logic_error("divergence");
        }
        active.clear();
        std::array<std::vector<int>, 5> extra;
        for (int e = 0; e < 3 * size; ++e) {
            if (current[e] != 0 || other[e] != 0) {
                active.push_back(e);
                ++occupied;
            } else {
                const double u = fill.draw();
                for (int j = 1; j < int(opening.size()); ++j)
                    if (u < opening[j]) extra[j].push_back(e);
            }
        }
        for (int j = 0; j < int(opening.size()); ++j) {
            cluster.clear();
            bool winding = false;
            for (const auto *list : {&active, &extra[j]}) {
                for (int e : *list)
                    if (cluster.join(e/3, neighbor[e/3][2*(e%3)], e%3 == 0))
                        winding = true;
            }
            wrap[j] += winding;
            largest[j] += cluster.largest() / double(size);
        }
    }
    for (int j = 0; j < int(opening.size()); ++j)
        std::cout << std::setprecision(8) << beta << ' ' << side << ' '
                  << warm << ' ' << count << ' ' << stride << ' ' << seed << ' '
                  << steps / double(count) / stride << ' '
                  << occupied / double(count) / (3*size) << ' ' << opening[j] << ' '
                  << wrap[j] / count << ' ' << largest[j] / count << '\n';
}
