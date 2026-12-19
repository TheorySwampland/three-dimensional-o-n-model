// Exact certificate for bounded-size four-port substitutions. See core.md.
// Compile with a C++17 compiler. Signed 64-bit bounds are proved in core.md.
#ifdef NDEBUG
#error "This certificate requires enabled assertions"
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>

#include <vector>

using std::array;
using std::cout;
using std::vector;
using I = std::int64_t;

using V = array<int, 4>;
using Ports = array<V, 6>;
struct Atom {
  int value[6];
  int k, coef;
  int operator[](int i) const { return value[i]; }
};
array<Atom, 15> family() {
  array<Atom, 15> A{};
  for (int i = 0; i < 3; i++) {
    for (int s = 0; s < 4; s++) {
      auto &a = A[4 * i + s];
      int J[3] = {};
      J[(i + 1) % 3] = 2 * (s >> 1);
      J[(i + 2) % 3] = 2 * (s & 1);
      a.k = J[0] + J[1] + J[2];
      a.coef = 1;
      for (int j = 0; j < 3; j++) {
        a.value[j] = 2 * (i != j) + J[j];
        a.value[j + 3] = 2 * (i == j) + a.k / 2;
      }
    }
    auto &a = A[12 + i];
    a.k = 1;
    a.coef = 4;
    for (int j = 0; j < 3; j++) {
      a.value[j] = 1 + (i == j);
      a.value[j + 3] = 1;
    }
  }
  return A;
}
I powi(I x, int n) {
  I r = 1;
  while (n--)
    r *= x;
  return r;
}
struct Coeff {
  int arity;
  vector<I> data;
  Coeff(int n, int skip)
      : arity(n - (skip == 0 ? 0 : ((skip & (skip - 1)) == 0 ? 1 : 2))),
        data(powi(6, arity)) {}
  void add(int idx, I w) { data[idx] += w; }
  // Contract the mode of each unmarked vertex against the 15 rows
  // of the atom table. Initial indices are radix 6, output radix 15.
  void evaluate(const array<Atom, 15> &A) {
    I low = 1, high = data.size();
    for (int i = 0; i < arity; i++) {
      high /= 6;
      vector<I> next(low * 15 * high);
      for (int j = 0; j < high; j++)
        for (int u = 0; u < 15; u++) {
          for (int z = 0; z < 6; z++)
            if (A[u][z]) {
              auto to = next.data() + low * (j * 15 + u);
              auto from = data.data() + low * (j * 6 + z);
              for (int a = 0; a < low; a++)
                to[a] += A[u][z] * from[a];
            }
        }
      low *= 15;
      data.swap(next);
    }
  }
};
struct Module {
  int n;
  vector<std::pair<int, int>> ed;
  vector<int> pos[6];
  vector<int> tree, loop;
  Coeff K;
  vector<Coeff> A, B, C;
  Module(int N, vector<std::pair<int, int>> absent) : n(N), K(n, 0) {
    for (int i = 0; i < 4; i++)
      pos[i].push_back(-1);
    for (int i = 0; i < n; i++)
      for (int j = i + 1; j < n; j++) {
        if (std::find(absent.begin(), absent.end(), std::make_pair(i, j)) !=
            absent.end())
          continue;
        int r = ed.size();
        ed.push_back({i, j});
        pos[i].push_back(r);
        pos[j].push_back(r);
      }
    array<int, 6> seen{};
    seen[0] = 1;
    for (int i = 1; i < n; i++) {
      bool ok = false;
      for (int k = 0; k < (int)ed.size(); k++) {
        auto [x, y] = ed[k];
        if (seen[x] != seen[y]) {
          tree.push_back(k);
          if (seen[y])
            std::swap(ed[k].first, ed[k].second);
          seen[x] = seen[y] = 1;
          ok = true;
          break;
        }
      }
      assert(ok);
    }
    std::reverse(tree.begin(), tree.end());
    for (int i = 0; i < (int)ed.size(); i++)
      if (std::find(tree.begin(), tree.end(), i) == tree.end())
        loop.push_back(i);
    assert((int)loop.size() == n - 1);
    for (int i = 0; i < n; i++) {
      assert(pos[i].size() == 4);
      A.emplace_back(n, 1 << i);
      for (int z = 0; z < 3; z++)
        B.emplace_back(n, 1 << i);
      for (int j = 0; j < i; j++)
        C.emplace_back(n, (1 << i) | (1 << j));
    }
  }
  static void enter(V &z, int f) { z[std::abs(f) - 1] += f > 0 ? 1 : -1; }
  static int read(const V &z) {
    int x = 0;
    for (int i = 0; i < 4; i++)
      if (z[i]) {
        if (x || std::abs(z[i]) != 1)
          return 0;
        x = (i + 1) * z[i];
      }
    return x;
  }
  // a,b select an ordered placement of the two marks. A value -1
  // means the specified mark is absent. Tree states are then forced
  // by the n-1 independent edge states outside the spanning tree.
  void observe(V ext, int t, int a = -1, int b = -1) {
    Ports base{};
    if (a >= 0)
      base[a] = {1, 1, 1, 1};
    if (b >= 0) {
      if (a == b)
        base[a] = {2, 2, 0, 0};
      else
        base[b] = {1, 1, -1, -1};
    }
    for (int i = 0; i < 4; i++)
      enter(base[i], -ext[i]);
    for (int s = 0; s < powi(8, n - 1); s++) {
      Ports z = base;
      array<int, 10> val{};
      int r = s;
      for (int e : loop) {
        int g = (r & 3) + 1;
        if (r & 4)
          g = -g;
        r >>= 3;
        auto [x, y] = ed[e];
        enter(z[x], -g);
        enter(z[y], g);
        val[e] = g;
      }
      bool ok = true;
      for (int e : tree) {
        auto [x, y] = ed[e];
        int g = read(z[y]);
        if (!g) {
          ok = false;
          break;
        }
        val[e] = -g;
        enter(z[x], g);
      }
      if (!ok)
        continue;
      assert((z[0] == V{0, 0, 0, 0}));
      int idx = 0, h = -1;
      for (int i = n - 1; i >= 0; i--) {
        // An isolated mark forces all four colours to be distinct.
        // Its local coefficient is A for either choice of charge.
        if (a != b && (i == a || i == b))
          continue;
        V y{};
        for (int j = 0; j < 4; j++) {
          int k = pos[i][j];
          y[j] = (k < 0 ? ext[i] : (ed[k].first == i ? val[k] : -val[k]));
        }
        bool mono = std::abs(y[0]) == std::abs(y[1]) &&
                    std::abs(y[0]) == std::abs(y[2]) &&
                    std::abs(y[0]) == std::abs(y[3]);
        int target = (i == a || mono) ? y[0] : -y[0];
        int j = int(std::find(y.begin() + 1, y.end(), target) - y.begin());
        assert(j < 4);
        if (i == a)
          h = j - 1;
        else
          idx = 6 * idx + (mono ? 0 : 3) + j - 1;
      }
      if (a < 0)
        K.add(idx, t);
      else if (b < 0)
        A[a].add(idx, 1);
      else if (a == b) {
        assert(h >= 0);
        B[3 * a + h].add(idx, 1);
      } else {
        int i = std::max(a, b), j = std::min(a, b);
        C[i * (i - 1) / 2 + j].add(idx, 1);
      }
    }
  }
  // Accumulate 2K, the one-mark polynomial, the three diagonal
  // channels at each vertex and the unordered mixed coefficients.
  void generate() {
    for (int i = 1; i <= 3; i++) {
      V l{}, r{}, b{};
      for (int j = 0; j < 4; j++) {
        l[j] = (j == 0 || j == i) ? 1 : -1;
        r[j] = (j == 0 ? 1 : j == i ? -1 : (j ^ i) > j ? 2 : -2);
        b[j] = (j == 0 || j == i) ? 1 : 2;
      }
      observe(l, -1);
      observe(r, 2);
      for (int u = 0; u < n; u++)
        for (int v = 0; v < n; v++)
          observe(b, 1, u, v);
    }
    for (int u = 0; u < n; u++)
      observe({1, 2, 3, 4}, 1, u);
  }
  void run() {
    auto atoms = family();
    K.evaluate(atoms);
    for (auto *list : {&A, &B, &C})
      for (auto &t : *list)
        t.evaluate(atoms);
    I zero = 0, checked = 0;
    for (I id = 0; id < (I)K.data.size(); id++) {
      I y = id, k = K.data[id];
      assert(k >= 0);
      I s[6]{};
      int choice[6]{}, ix[6]{}, act[6]{}, cnt = 0;
      for (int i = 0; i < n; i++) {
        choice[i] = int(y % 15);
        y /= 15;
        auto a = atoms[choice[i]];
        if (!a.k)
          continue;
        int x = id % powi(15, i) + y * powi(15, i);
        ix[i] = x;
        s[i] = A[i].data[x];
        if (!s[i])
          continue;
        I r = B[3 * i].data[x], g = B[3 * i + 1].data[x],
          b = B[3 * i + 2].data[x];
        I u = r + g + b - std::max({r, g, b});
        // u is twice the least diagonal coefficient.
        assert(k * u >= a.coef * a.k * s[i] * s[i]);
        act[cnt++] = i;
      }
      if (!cnt) {
        zero++;
        continue;
      }
      for (int u = 1; u < cnt; u++)
        for (int v = 0; v < u; v++) {
          int i = act[u], j = act[v];
          // ix[i] omits i. The smaller index j is unchanged.
          int x = ix[i] % powi(15, j) + ix[i] / powi(15, j + 1) * powi(15, j);
          I c = C[i * (i - 1) / 2 + j].data[x];
          assert(k * c >= s[i] * s[j]);
        }
      checked++;
    }
    assert(zero + checked == powi(15, n));
    cout << "n " << n << " zero " << zero << " checked " << checked << "\n"
         << std::flush;
  }
};
int main() {
  using E = vector<std::pair<int, int>>;
  vector<E> graphs = {{},
                      {{0, 1}, {2, 3}},
                      {{4, 5}, {0, 1}, {1, 2}, {2, 3}, {0, 3}},
                      {{0, 4}, {0, 5}, {1, 2}, {1, 3}, {2, 3}},
                      {{0, 4}, {0, 1}, {1, 2}, {2, 3}, {3, 5}}};
  // The absent edge sets specify K4, the wheel, and complements of
  // P2+C4, P3+C3 and P6, respectively. Vertices 0..3 carry the legs.
  for (auto g : graphs) {
    int n = g.empty() ? 4 : g.size() == 2 ? 5 : 6;
    Module x(n, g);
    x.generate();
    x.run();
  }
}
