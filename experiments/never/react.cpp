// react.cpp: a description made from the machine's own behaviour, no memory, no named kind. Two left halves of the tape are "equal to depth k" if, entered from the right in any state, the machine leaves them again in the same state (or stops, or stays too long) and what it leaves behind is equal to depth k-1. One representative per class; the check is closure() of never.c, unchanged.
// c++ -O2 -shared -fPIC -std=c++17 -o react.dylib react.cpp
#include <cstdint>
#include <map>
#include <string>
#include <vector>
typedef std::string W;   // cells, nearest to the head last; leading 0 cells dropped
struct M { const int8_t *tr; int n, L; long mv; std::map<std::pair<W, int>, std::pair<int, W>> memo; std::map<std::vector<int>, int> ids; std::map<std::pair<W, int>, int> sig;
  static void trim(W &w) { size_t i = 0; while (i < w.size() && !w[i]) i++; if (i) w.erase(0, i); }
  std::pair<int, W> enter(const W &w, int q) { auto key = std::make_pair(w, q); auto it = memo.find(key); if (it != memo.end()) return it->second; W t = w; long p = (long)t.size() - 1; if (p < 0) { t.insert(0, 1, 0); p = 0; } int out = -2;
    for (int s = 0; s < L; s++) { mv++; int x = tr[2 * q + t[p]]; if (x < 0) { out = -1; break; } t[p] = (char)(x & 1); q = x >> 2; if (x & 2) { if (++p == (long)t.size()) { out = q; break; } } else if (--p < 0) { t.insert(0, 1, 0); p = 0; } }
    if (out < 0) t.clear(); else trim(t); return memo[key] = std::make_pair(out, t); }
  int cls(const W &w, int k) { if (!k) return 0; auto key = std::make_pair(w, k); auto it = sig.find(key); if (it != sig.end()) return it->second; std::vector<int> v{k}; for (int q = 0; q < n; q++) { auto r = enter(w, q); v.push_back(r.first); v.push_back(r.first < 0 ? 0 : cls(r.second, k - 1)); mv++; } auto a = ids.emplace(v, (int)ids.size() + 1).first; return sig[key] = a->second; } };
// d: room for 2*cap bytes. returns number of classes, 0 = more than cap
extern "C" int react(const int8_t *tr, int n, int k, int L, int cap, uint8_t *d, long *moves) {
  M m{tr, n, L, 0, {}, {}, {}}; std::map<int, int> num; std::vector<W> rep; num[m.cls("", k)] = 0; rep.push_back(""); int res = 1;
  for (size_t i = 0; i < rep.size() && res; i++) for (int a = 0; a < 2; a++) { W w = rep[i]; w.push_back((char)a); M::trim(w); int c = m.cls(w, k); auto it = num.find(c); if (it == num.end()) { if ((int)rep.size() >= cap || m.mv > 20000000) { res = 0; break; } it = num.emplace(c, (int)rep.size()).first; rep.push_back(w); } d[2 * i + a] = (uint8_t)it->second; }
  *moves += m.mv; return res ? (int)rep.size() : 0; }
