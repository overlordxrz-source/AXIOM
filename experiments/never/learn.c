// learn.c: the search of never.c with the order of its choices taken from a table (experience), nothing else changed. Includes never.c, so the checker is the same code.
// Situation tables: A = where we are in the automaton (level, classes used, which move is asked for, its sister move, the option); B = how the option relates to what is there.
#include "never.c"
#define NA (8 * 8 * 16 * 9 * 9)
#define NB (8 * 96)
typedef struct { int mode, order2; const double *sa, *sb; uint64_t s; int64_t *log; long nl, cl; } Ex;   // mode 0 fixed (order2), 1 table A, 2 table B, 3 random
static uint64_t er(Ex *x) { x->s ^= x->s << 13; x->s ^= x->s >> 7; x->s ^= x->s << 17; return x->s * 0x2545F4914F6CDD1DULL; }
static int states_at(Lz *z, int v) { int m = 0; for (int q = 0; q < z->n; q++) for (int s = 0; s < 2 && !(m >> q & 1); s++) { size_t a = (size_t)(2 * (v * z->n + q) + s) * z->C, b = a + z->C; for (size_t k = a; k < b; ) { if (!(k & 31) && k + 32 <= b) { if (z->seen[k >> 5]) { m |= 1 << q; break; } k += 32; } else { if (z->seen[k >> 5] >> (k & 31) & 1) { m |= 1 << q; break; } k++; } } } return m; }
static int ldfs2(Lz *z, Ex *x) {
  int key = -1; if (z->korder == 0) { for (int k = 0; k < 2 * z->used; k++) if (z->d[k] < 0 && z->wh[k]) { key = k; break; } } else { int best = 0; for (int k = 0; k < 2 * z->used; k++) if (z->d[k] < 0 && z->wh[k]) { int c = 0; for (int32_t i = z->wh[k]; i; i = z->wn_x[i]) c++; if (c > best) best = c, key = k; } }
  if (key < 0) return 1;
  int nv = z->used + (z->used < z->K), sis = z->d[key ^ 1] + 1, a = key >> 1, opt[LK + 1], ia[LK + 1], ib[LK + 1]; double sc[LK + 1]; int qw = 0; for (int32_t i = z->wh[key]; i; i = z->wn_x[i]) qw |= 1 << (z->tr[(z->wn_k[i] / z->C) % (2 * z->n)] >> 2);
  for (int i = 0; i < nv; i++) { int v = x->order2 == 0 ? i : x->order2 == 1 ? nv - 1 - i : (nv > z->used ? (i == 0 ? z->used : i - 1) : i), rel; if (v == z->used) rel = 0; else { int qv = states_at(z, v); rel = !qv ? 5 : (qw & ~qv) == 0 ? 1 : (qv & ~qw) == 0 ? 2 : (qv & qw) ? 3 : 4; }
    opt[i] = v; ia[i] = (((z->K - 1) * 8 + z->used - 1) * 16 + key) * 81 + sis * 9 + v; ib[i] = (z->K - z->used) * 96 + rel * 16 + (v == a) * 8 + (v == 0) * 4 + (v + 1 == sis) * 2 + (v == z->used - 1);
    sc[i] = x->mode == 1 ? x->sa[ia[i]] : x->mode == 2 ? x->sb[ib[i]] : x->mode == 3 ? (double)(er(x) >> 12) : 0; }
  for (int i = 1; i < nv; i++) { int o = opt[i], A = ia[i], B = ib[i]; double s = sc[i]; int j = i - 1; for (; j >= 0 && sc[j] < s; j--) opt[j + 1] = opt[j], ia[j + 1] = ia[j], ib[j + 1] = ib[j], sc[j + 1] = sc[j]; opt[j + 1] = o; ia[j + 1] = A; ib[j + 1] = B; sc[j + 1] = s; }   // stable: ties keep the fixed order
  for (int i = 0; i < nv; i++) { int v = opt[i]; if (z->mv > z->budget) return -1; z->tries++; long m0 = z->mv; size_t mark = z->nt; int u0 = z->used; z->d[key] = v; if (v == z->used) z->used++; z->fail = 0; z->top = 0;
    for (int32_t j = z->wh[key]; j && !z->fail; j = z->wn_x[j]) lright(z, z->wn_k[j]);
    lprop(z); int r = z->fail ? 0 : ldfs2(z, x); if (x->log && x->nl < x->cl && r >= 0) { int64_t *g = x->log + 4 * x->nl++; g[0] = ia[i]; g[1] = ib[i]; g[2] = z->mv - m0; g[3] = r; }
    if (r) return r; lundo(z, mark); z->used = u0; z->d[key] = -1; z->fail = 0; }
  return 0;
}
// levels 1.. Kmax, both sides each, as lazy_many. out res: found, side, classes; cost: moves below the level that ends it, moves in it, tries
long search_many(const tr_t *m, long nm, int n, int Kmax, int korder, long budget, int mode, int order2, const double *sa, const double *sb, uint64_t seed, int logfrom, int64_t *log, long cl, int8_t *res, int64_t *cost, int8_t *dout) {
  Ex x = {mode, order2, sa, sb, seed * 0x9E3779B97F4A7C15ULL + 1, 0, 0, cl};
  for (long i = 0; i < nm; i++) { tr_t mi[2 * MAXQ]; const tr_t *t0 = m + i * 2 * n; mirror(t0, n, mi); long tot = 0, tries = 0, below = 0; res[3 * i] = 0; memset(dout + i * 2 * LK, -1, 2 * LK);
    for (int K = 1; K <= Kmax && !res[3 * i]; K++) { below = tot; x.log = (log && K >= logfrom) ? log : 0; for (int s = 0; s < 2; s++) { Lz z; linit(&z, s ? mi : t0, n, K); z.korder = korder; z.mv = z.tries = 0; z.budget = budget - tot; ladd(&z, 0, 0); lprop(&z); int r = z.fail ? 0 : ldfs2(&z, &x); tot += z.mv; tries += z.tries; if (r) { memcpy(dout + i * 2 * LK, z.d, 2 * K); res[3 * i] = r; res[3 * i + 1] = s; res[3 * i + 2] = K; } lfree(&z); if (r) break; } }
    if (!res[3 * i]) below = tot; cost[3 * i] = below; cost[3 * i + 1] = tot - below; cost[3 * i + 2] = tries; }
  return x.nl; }
