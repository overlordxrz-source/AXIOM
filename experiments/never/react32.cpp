// react32.cpp: react.cpp with room for more than 255 classes, and a sparse checker written separately from closure() (summaries per entry, hash sets). c++ -O2 -shared -fPIC -std=c++17
#include <cstdint>
#include <unordered_set>
#include <vector>
#define react react8
#include "react.cpp"
#undef react
extern "C" int react32(const int8_t *tr, int n, int k, int L, int cap, int32_t *d, long *moves) {
  M m{tr, n, L, 0, {}, {}, {}}; std::map<int, int> num; std::vector<W> rep; num[m.cls("", k)] = 0; rep.push_back(""); int res = 1;
  for (size_t i = 0; i < rep.size() && res; i++) for (int a = 0; a < 2; a++) { W w = rep[i]; w.push_back((char)a); M::trim(w); int c = m.cls(w, k); auto it = num.find(c); if (it == num.end()) { if ((int)rep.size() >= cap || m.mv > 20000000) { res = 0; break; } it = num.emplace(c, (int)rep.size()).first; rep.push_back(w); } d[2 * i + a] = it->second; }
  *moves += m.mv; return res ? (int)rep.size() : 0; }
// 1: no halting state reachable. 0: reachable. -1: over budget
extern "C" int check32(const int8_t *tr, int n, const int32_t *d, int na, long bud) {
  typedef uint64_t U; int X = na * n * 2; std::unordered_set<U> seen, inL, ret, call, lft; std::vector<std::vector<int>> L(na), R(X + 1), Cr(X + 1), Cw(X + 1), Fr(na), Fq(na), Fw(na); std::vector<U> todo; long mv = 0; U Z = X + 1;
  auto id = [&](int a, int q, int s) { return (a * n + q) * 2 + s; };
  auto add = [&](int r, int x) { mv++; U k = (U)r * Z + x; if (seen.insert(k).second) todo.push_back(k); };          // r = X: empty right side
  auto link = [&](int e, int r, int w) { if (call.insert((U)e * Z * 2 + r * 2 + w).second) { Cr[e].push_back(r); Cw[e].push_back(w); add(e, e); for (size_t i = 0; i < R[e].size(); i++) add(r, R[e][i] * 2 + w); } };
  L[0].push_back(0); inL.insert(0); add(X, id(0, 0, 0));
  while (!todo.empty()) { if (mv > bud) return -1; U k = todo.back(); todo.pop_back(); int r = k / Z, x = k % Z, s = x & 1, q = (x >> 1) % n, a = x / (2 * n), t = tr[2 * q + s]; if (t < 0) return 0; int w = t & 1, q2 = t >> 2;
    if (t & 2) { int a2 = d[2 * a + w]; if (inL.insert((U)a2 * 2 * na + 2 * a + w).second) { L[a2].push_back(2 * a + w); for (size_t i = 0; i < Fr[a2].size(); i++) link(id(a, Fq[a2][i], w), Fr[a2][i], Fw[a2][i]); }
      if (r == X) add(X, id(a2, q2, 0)); else if (ret.insert((U)r * Z + a2 * n + q2).second) { R[r].push_back(a2 * n + q2); for (size_t i = 0; i < Cr[r].size(); i++) add(Cr[r][i], (a2 * n + q2) * 2 + Cw[r][i]); } }
    else if (lft.insert(((U)a * Z + r) * 2 * n + 2 * q2 + w).second) { Fr[a].push_back(r); Fq[a].push_back(q2); Fw[a].push_back(w); for (size_t i = 0; i < L[a].size(); i++) link(id(L[a][i] >> 1, q2, L[a][i] & 1), r, w); } }
  return 1; }
