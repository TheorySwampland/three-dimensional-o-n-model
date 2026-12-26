// 三维删直边的整数上界。只用标准 C++17，复算说明见 cavity.md。
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>

using namespace std;

constexpr int radius = 12, side = 2 * radius + 1;
constexpr int volume = side * side * side, center = volume / 2;
constexpr int scale = 100000000;
constexpr int step[6] = {1, -1, side, -side, side * side, -side * side};
constexpr int opposite(int a) { return a ^ 1; }

// 每一个状态记末两步 a,b 及再前一步是否为 b 的反向。
struct State { int a, b, flag; };
struct Move { int dir, state; };
using Row = array<int, 54>;
int upward(int sum) {
    return int(min<int64_t>(scale, (int64_t(sum) * 201 + 999) / 1000));
}
int main() {
    vector<State> state;
    int index[6][6][2] = {};
    for (int a = 0; a < 6; ++a)
        for (int b = 0; b < 6; ++b) {
            if (a == opposite(b)) continue;
            for (int flag = 0; flag <= int(a != b); ++flag) {
                index[a][b][flag] = int(state.size());
                state.push_back({a,b,flag});
            }
        }
    if (state.size() != 54) return 1;
    array<array<Move,5>,54> move = {};
    array<int,54> count = {};
    for (int s = 0; s < 54; ++s) {
        auto [a,b,flag] = state[s];
        for (int c = 0; c < 6; ++c) {
            if (c == opposite(b) || (flag && c == opposite(a))) continue;
            move[s][count[s]++] = {c,index[b][c][c == opposite(a)]};
        }
    }
    vector<array<int,6>> neighbor(volume);
    vector<bool> boundary(volume,false);
    for (int i = 0; i < volume; ++i)
        for (int d = 0; d < 6; ++d) {
            const int stride = abs(step[d]);
            int coord = i / stride % side;
            bool wrap = coord + (step[d] > 0 ? 1 : -1) < 0 ||
                        coord + (step[d] > 0 ? 1 : -1) >= side;
            if (wrap) boundary[i] = true;
            neighbor[i][d] = i + step[d] * (wrap ? 1 - side : 1);
        }
    vector<Row> f(volume), g(volume);
    for (auto &row : f) row.fill(scale);
    for (int pass = 0; pass < 2; ++pass) {
        if (pass == 1) f[center].fill(0);
        g = f;
        for (int round = 0; round < 400; ++round) {
            for (int i = 0; i < volume; ++i) {
                if (i == center + 1) continue;
                if (pass == 1 && (i == center || boundary[i])) continue;
                for (int s = 0; s < 54; ++s) {
                    int sum = 0;
                    for (int j = 0; j < count[s]; ++j) {
                        auto [dir, next] = move[s][j];
                        sum += f[neighbor[i][dir]][next];
                    }
                    g[i][s] = upward(sum);
                }
            }
            f.swap(g);
        }
    }
    int sum = 0;
    for (int d = 1; d < 6; ++d)
        sum += f[center + step[d]][index[d][d][0]];
    cout << upward(sum) << '\n';
    return upward(sum) < 7900000 ? 0 : 1;
}
