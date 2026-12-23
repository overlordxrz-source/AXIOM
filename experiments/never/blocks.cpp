// blocks.cpp: "repeated word list" (known, human-made, no memory): the tape as blocks of l cells; the same block T or more times in a row becomes "T or more". Follows section 4.5 of arXiv 2509.12337.
// c++ -O2 -shared -fPIC -std=c++17 -o blocks.dylib blocks.cpp
#include <cstdint>
#include <string>
#include <unordered_set>
#include <vector>
struct B { uint64_t w; int c; };   // word (bit i = cell i from the left), count; c = -1: "T or more"
typedef std::vector<B> Side;       // nearest block last
struct C { Side s[2]; int q, dir; };   // the head stands at the edge and is about to enter the nearest block of side dir (1 = right)
static std::string key(const C &c) { std::string k; k.push_back((char)(c.q * 2 + c.dir)); for (int i = 0; i < 2; i++) { k.push_back((char)c.s[i].size()); for (auto &b : c.s[i]) { k.append((const char *)&b.w, 8); k.push_back((char)b.c); } } return k; }
static void push(Side &s, uint64_t w, int T) { if (s.empty() && !w) return; if (!s.empty() && s.back().w == w) { if (s.back().c > 0 && ++s.back().c >= T) s.back().c = -1; return; } s.push_back({w, 1}); if (T <= 1) s.back().c = -1; }
static void tidy(Side &s) { while (!s.empty() && s.front().w == 0) s.erase(s.begin()); }   // an all-0 far end is the empty tape
// returns 1 = never stops, 0 = a stop is reached in the picture, -1 = too many pictures, -2 = the head stays in one block for ever or too long
extern "C" int blocks(const int8_t *tr, int l, int T, int cap, int maxstep, long *moves) {
  std::unordered_set<std::string> seen; std::vector<C> st; long mv = 0; int res = 1; auto add = [&](C &c) { tidy(c.s[0]); tidy(c.s[1]); mv++; if (c.s[0].size() > 100 || c.s[1].size() > 100) { res = -1; return; } if (seen.insert(key(c)).second) st.push_back(c); }; C c0; c0.q = 0; c0.dir = 1; add(c0);
  while (!st.empty() && res == 1) { if ((int)seen.size() > cap) { res = -1; break; } C c = st.back(); st.pop_back(); std::vector<C> next; uint64_t w = 0; Side &f = c.s[c.dir];
    if (f.empty()) next.push_back(c);
    else { w = f.back().w; if (f.back().c > 0) { if (--f.back().c == 0) f.pop_back(); next.push_back(c); } else { next.push_back(c); C d = c; d.s[c.dir].back().c = T - 1; if (T - 1 == 0) d.s[c.dir].pop_back(); next.push_back(d); } }
    int p = c.dir ? 0 : l - 1, q = c.q, n = 0; while (p >= 0 && p < l) { int x = tr[2 * q + (int)(w >> p & 1)]; mv++; if (x < 0) { res = 0; break; } w = (w & ~(1ULL << p)) | (uint64_t)(x & 1) << p; p += (x & 2) ? 1 : -1; q = x >> 2; if (++n > maxstep) { res = -2; break; } } if (res != 1) break;
    int out = p >= l; for (C &d : next) { push(d.s[1 - out], w, T); d.q = q; d.dir = out; add(d); if (res != 1) break; } }
  *moves += mv; return res; }
extern "C" void blocks_many(const int8_t *m, long nm, int states, int l, int T, int cap, int maxstep, int8_t *res, int64_t *mv) { for (long i = 0; i < nm; i++) { long c = 0; res[i] = (int8_t)blocks(m + 2 * states * i, l, T, cap, maxstep, &c); mv[i] = c; } }
