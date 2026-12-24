// 径向可达集，参数和读法见 slope.md。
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
    if (argc != 7) {
        std::cerr << "slope beta L warmup samples stride seed\n";
        return 1;
    }
    const double beta = std::stod(argv[1]);
    const int side = std::stoi(argv[2]), warm = std::stoi(argv[3]);
    const int count = std::stoi(argv[4]), stride = std::stoi(argv[5]);
    const std::uint64_t seed = std::stoull(argv[6]);
    if (!(beta > 0 && beta <= 1) || side < 8 || side % 2 || side > 256 ||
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
    std::vector<int> current(3 * size, 0);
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
    for (int k=0; k<warm; ++k) excursion();
    constexpr int trials=32, modes=5;
    std::vector<int> visited(size), active;
    std::vector<std::array<int,3>> xyz(size);
    for (int i=0; i<size; ++i)
        xyz[i]={i%side,(i/side)%side,i/(side*side)};
    std::array<long long,modes> hits{};
    // 同一条边两个方向都共用辅助数。只在一次可达性检验第一次碰到边时问。
    std::vector<double> toss(3*size);
    const double p=1.-1./weight[0], q=weight[1]/weight[0];
    long long steps=0, edges=0;
    for (int k=0; k<count; ++k) {
        for (int iter=0; iter<stride; ++iter) steps+=excursion();
        for (int e=0; e<3*size; ++e) {
            toss[e]=fill.draw();
            edges+=current[e]!=0;
        }
        for (int trial=0; trial<trials; ++trial) {
            const int x=int(size*fill.draw());
            const auto root=xyz[x];
            for (int mode=0; mode<modes; ++mode) {
                const int tag=1+mode+modes*(trial+trials*k);
                active.clear();
                active.push_back(x);
                visited[x]=tag;
                for (std::size_t t=0; t<active.size(); ++t) {
                    const int i=active[t];
                    std::array<int,3> p0{};
                    for (int a=0; a<3; ++a) {
                        int d=std::abs(root[a]-xyz[i][a]);
                        p0[a]=std::min(d,side-d);
                    }
                    const int radius=*std::max_element(p0.begin(),p0.end());
                    if (radius>=side/2-1) {
                        ++hits[mode];
                        break;
                    }
                    for (int a=0; a<6; ++a) {
                        const int j=neighbor[i][a];
                        if (visited[j]==tag) continue;
                        const int e=edge[i][a];
                        int d=std::abs(root[a/2]-xyz[j][a/2]);
                        d=std::min(d,side-d);
                        bool inward=d<p0[a/2];
                        bool occupied=current[e]!=0;
                        bool pass=false;
                        switch(mode) {
                            case 0: pass=occupied || toss[e]<p; break;
                            case 1: pass=inward || occupied; break;
                            case 2: pass=inward || occupied || toss[e]<p; break;
                            case 3: pass=occupied || toss[e]<q; break;
                            case 4: pass=inward || toss[e]<0.10; break;
                        }
                        if (!pass) continue;
                        visited[j]=tag;
                        active.push_back(j);
                    }
                }
            }
        }
    }
    std::cout << std::setprecision(8) << beta << ' ' << side << ' '
              << warm << ' ' << count << ' ' << stride << ' ' << seed
              << ' ' << steps/double(count)/stride << ' '
              << edges/double(count)/(3*size);
    for (auto v:hits) std::cout << ' ' << double(v)/count/trials;
    std::cout << '\n';
}
