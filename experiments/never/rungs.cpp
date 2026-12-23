// rungs.cpp: descriptions from PARTIAL versions of the reaction rule and from unrelated rules. Same checker as react32.cpp. A rule = bits: 1 nearest cell, 2 shift (class of the half without its nearest cell), 4 exit from the start state, 8 exits from all states, 16 what is left followed for the start state, 32 for all states, 64 / 128 length mod 2 / 3, 256 / 512 number of marks mod 2 / 3.
#include "react32.cpp"
#include <algorithm>
struct Q : M { int rule; int c2(const W &w, int k) { if (!k) return 0; auto key = std::make_pair(w, k); auto it = sig.find(key); if (it != sig.end()) return it->second; std::vector<int> v{k}; int ones = std::count(w.begin(), w.end(), (char)1); mv++;
    if (rule & 1) v.push_back(w.empty() ? 0 : w.back()); if (rule & 2) { W u = w; if (!u.empty()) u.pop_back(); v.push_back(c2(u, k - 1)); } if (rule & 64) v.push_back(w.size() % 2); if (rule & 128) v.push_back(w.size() % 3); if (rule & 256) v.push_back(ones % 2); if (rule & 512) v.push_back(ones % 3);
    for (int q = 0; q < n; q++) if ((rule & 40) || (!q && (rule & 20))) { auto r = enter(w, q); mv++; if ((rule & 8) || (!q && (rule & 4))) v.push_back(r.first); if ((rule & 32) || (!q && (rule & 16))) v.push_back(r.first < 0 ? -1 : c2(r.second, k - 1)); }
    auto a = ids.emplace(v, (int)ids.size() + 1).first; return sig[key] = a->second; } };
extern "C" int ruled(const int8_t *tr, int n, int rule, int k, int L, int cap, int32_t *d, long *moves) {
  Q m; m.tr = tr; m.n = n; m.L = L; m.mv = 0; m.rule = rule; std::map<int, int> num; std::vector<W> rep; num[m.c2("", k)] = 0; rep.push_back(""); int res = 1;
  for (size_t i = 0; i < rep.size() && res; i++) for (int a = 0; a < 2; a++) { W w = rep[i]; w.push_back((char)a); M::trim(w); int c = m.c2(w, k); auto it = num.find(c); if (it == num.end()) { if ((int)rep.size() >= cap || m.mv > 20000000) { res = 0; break; } it = num.emplace(c, (int)rep.size()).first; rep.push_back(w); } d[2 * i + a] = it->second; }
  *moves += m.mv; return res ? (int)rep.size() : 0; }
