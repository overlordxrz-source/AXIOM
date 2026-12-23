// windows.cpp: "n-gram closed position set" (known, human-made, no memory): what can lie near the head, windows of n cells on both sides; cells may carry the last h visits (state, symbol). Follows section 4.4 of arXiv 2509.12337.
// c++ -O2 -shared -fPIC -std=c++17 -o windows.dylib windows.cpp
#include <cstdint>
#include <unordered_set>
#include <unordered_map>
#include <vector>
typedef unsigned __int128 K; struct H { size_t operator()(K k) const { uint64_t a = (uint64_t)k, b = (uint64_t)(k >> 64); a ^= b * 0x9E3779B97F4A7C15ULL; a ^= a >> 31; a *= 0xBF58476D1CE4E5B9ULL; a ^= a >> 29; return a; } };
// returns 1 = never stops, 0 = the picture reaches a stop, -1 = more than cap pictures. moves: pictures offered + windows offered
extern "C" int windows(const int8_t *tr, int n_, int h, int cap, long *moves) {
  const int cb = 1 + 4 * h, wb = cb * n_; const K wm = (((K)1) << wb) - 1, cm = (((K)1) << cb) - 1, low = (((K)1) << (wb - cb)) - 1;   // window: nearest cell in the low bits
  std::unordered_map<K, std::vector<K>, H> ext[2]; std::unordered_set<K, H> win[2], seen; std::unordered_map<K, std::vector<K>, H> wait[2]; std::vector<K> st; long mv = 0; int res = 1;
  auto pack = [&](K l, K r, int q, K c) { return (((l << wb | r) << cb | c) << 3) | (K)q; };
  auto add = [&](K l, K r, int q, K c) { mv++; K k = pack(l, r, q, c); if (seen.insert(k).second) st.push_back(k); };
  auto addwin = [&](int s, K w) { mv++; if (!win[s].insert(w).second) return; K pre = w & low, last = w >> (wb - cb); ext[s][pre].push_back(last); auto it = wait[s].find(pre); if (it != wait[s].end()) { std::vector<K> v = it->second; for (K k : v) { int q = (int)(k & 7); K c = k >> 3 & cm, o = k >> (3 + cb) & wm; K nw = pre | last << (wb - cb); if (s) add(o, nw, q, c); else add(nw, o, q, c); } } };
  addwin(0, 0); addwin(1, 0); add(0, 0, 0, 0);
  while (!st.empty()) { if ((int)seen.size() > cap) { res = -1; break; } K k = st.back(); st.pop_back(); int q = (int)(k & 7); K c = k >> 3 & cm, r = k >> (3 + cb) & wm, l = k >> (3 + cb + wb) & wm; int s = (int)(c & 1), x = tr[2 * q + s]; if (x < 0) { res = 0; break; }
    K hist = c >> 1; if (h) hist = ((hist << 4) | (K)(2 * q + s + 1)) & ((((K)1) << (4 * h)) - 1); K nc = hist << 1 | (K)(x & 1); int q2 = x >> 2, right = x >> 1 & 1; K &a = right ? l : r, &b = right ? r : l;   // a: side the written cell joins; b: side the head moves into
    int sa = right ? 0 : 1, sb = 1 - sa; addwin(sa, a); K na = ((a << cb) | nc) & wm, head = b & cm, pre = b >> cb;    // next window on side b: pre + one unknown cell at the far end
    K w = ((na << (3 + cb)) | (head << 3)) | (K)q2; wait[sb][pre].push_back(w); auto it = ext[sb].find(pre); if (it != ext[sb].end()) { std::vector<K> v = it->second; for (K last : v) { K nb = pre | last << (wb - cb); if (sb) add(na, nb, q2, head); else add(nb, na, q2, head); } } }
  *moves += mv; return res; }
extern "C" void windows_many(const int8_t *m, long nm, int states, int n, int h, int cap, int8_t *res, int64_t *mv) { for (long i = 0; i < nm; i++) { long c = 0; res[i] = (int8_t)windows(m + 2 * states * i, n, h, cap, &c); mv[i] = c; } }
