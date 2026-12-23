// never.c: small Turing machines on an empty tape. Lists them, detects loops, and checks whether a finite automaton proves "never stops". Everything is counted.
// cc -O2 -shared -fPIC -o never.dylib never.c        (used from count.py through ctypes)
//
// Machine: n states, symbols 0/1; tr[2*q+s] = w | mv<<1 | nx<<2 with mv 1 = right, 0 = left; -1 = undefined = the machine stops here.
// Proof object: an automaton A reading the LEFT half of the tape from far left towards the head; class 0 is the empty (all-0) half, so d[0][0] must be 0.
// The RIGHT half is kept exactly (as the stack of a pushdown system), so the only thing to be found is A. For the other side the mirrored machine is used.
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#define MAXQ 6
#define UNDEF (-1)
typedef int8_t tr_t;

// ---------------------------------------------------------------- running
// returns steps made when an undefined move was met (then *hq,*hs say where), or -1 if none within T. tape: caller's buffer of 2T+3 bytes.
static long run(const tr_t *tr, long T, uint8_t *tape, int *hq, int *hs) {
  memset(tape, 0, 2 * T + 3); long p = T + 1; int q = 0;
  for (long t = 0; t <= T; t++) { int s = tape[p]; tr_t x = tr[2 * q + s]; if (x == UNDEF) { *hq = q; *hs = s; return t; } if (t == T) break; tape[p] = x & 1; p += (x & 2) ? 1 : -1; q = x >> 2; }
  return -1;
}

// ---------------------------------------------------------------- listing (tree normal form, first move 1RB)
typedef struct { int n; long T; uint8_t *tape; int8_t *out; int32_t *branch; long cap, nout, nstop, nnode, maxt; long hist[8]; int depth_branch; long nbranch; } En;
static void rec(En *e, tr_t *tr, int used, int depth, int32_t br) {
  int hq, hs; e->nnode++; long t = run(tr, e->T, e->tape, &hq, &hs);
  if (t < 0) { if (e->nout < e->cap && e->out) { memcpy(e->out + e->nout * 2 * e->n, tr, 2 * e->n); e->branch[e->nout] = br; } e->nout++; return; }   // no stop seen: a problem
  e->nstop++; if (t + 1 > e->maxt) e->maxt = t + 1;                                       // the machine that stops here (the stopping move counts as a step)
  int und = 0; for (int i = 0; i < 2 * e->n; i++) und += tr[i] == UNDEF; if (und <= 1) return;   // the last undefined move stays the stop
  int top = used < e->n ? used : e->n - 1;
  for (int nx = 0; nx <= top; nx++) for (int mv = 1; mv >= 0; mv--) for (int w = 0; w < 2; w++) {
    tr[2 * hq + hs] = w | mv << 1 | nx << 2; int32_t b = br; if (depth + 1 == e->depth_branch) b = (int32_t)e->nbranch++;
    rec(e, tr, nx == used ? used + 1 : used, depth + 1, b); }
  tr[2 * hq + hs] = UNDEF;
}
// stats: nout, nstop, nnode, maxt, nbranch
void list_machines(int n, long T, int depth_branch, int8_t *out, int32_t *branch, long cap, long *stats) {
  En e; memset(&e, 0, sizeof e); e.n = n; e.T = T; e.tape = malloc(2 * T + 3); e.out = out; e.branch = branch; e.cap = cap; e.depth_branch = depth_branch;
  tr_t tr[2 * MAXQ]; memset(tr, UNDEF, sizeof tr); tr[0] = 1 | 1 << 1 | 1 << 2; rec(&e, tr, 2, 1, -1); stats[0] = e.nout; stats[1] = e.nstop; stats[2] = e.nnode; stats[3] = e.maxt; stats[4] = e.nbranch; free(e.tape);
}

// ---------------------------------------------------------------- loops (Lin's recurrence and plain cycles), exact comparison of the tape
// 1 = plain cycle, 2 = repeats while moving right, 3 = while moving left, 0 = not found, -1 = it stops. *cost: steps run + cells compared
int loops(const tr_t *tr, long T, long *cost) {
  long W = 2 * T + 3; uint8_t *a = calloc(W, 1), *fin = malloc(W), *b = calloc(W, 1); int32_t *pos = malloc((T + 1) * sizeof *pos); uint8_t *st = malloc(T + 1); long c = 0, p = T + 1; int q = 0, res = 0;
  long lo = p, hi = p, jr = -1, jl = -1; uint8_t *tr_r = malloc(W), *tr_l = malloc(W);
  for (long t = 0; t <= T; t++) { pos[t] = (int32_t)p; st[t] = q; if (p > hi) hi = p, jr = t; if (p < lo) lo = p, jl = t; if (t == T) break; int s = a[p]; tr_t x = tr[2 * q + s]; if (x == UNDEF) { res = -1; goto end; } a[p] = x & 1; p += (x & 2) ? 1 : -1; q = x >> 2; c++; }
  memcpy(fin, a, W);
  // tapes at the last records
  { uint8_t *g = calloc(W, 1); long pp = T + 1; int qq = 0; for (long t = 0; t < T; t++) { if (t == jr) memcpy(tr_r, g, W); if (t == jl) memcpy(tr_l, g, W); tr_t x = tr[2 * qq + g[pp]]; g[pp] = x & 1; pp += (x & 2) ? 1 : -1; qq = x >> 2; } if (jr == T) memcpy(tr_r, g, W); if (jl == T) memcpy(tr_l, g, W); free(g); }
  { // backwards extremes: lowest and highest head place between t and the record
    int32_t *mr = malloc((T + 1) * sizeof *mr), *ml = malloc((T + 1) * sizeof *ml); int32_t v; if (jr >= 0) { v = pos[jr]; for (long t = jr; t >= 0; t--) { if (pos[t] < v) v = pos[t]; mr[t] = v; } } if (jl >= 0) { v = pos[jl]; for (long t = jl; t >= 0; t--) { if (pos[t] > v) v = pos[t]; ml[t] = v; } }
    long h2 = T + 1, l2 = T + 1; p = T + 1; q = 0;
    for (long t = 0; t < T && !res; t++) {
      if (st[t] == st[T] && pos[t] == pos[T]) { long k = lo; for (; k <= hi; k++) { c++; if (b[k] != fin[k]) break; } if (k > hi) { res = 1; break; } }
      if (p > h2 || t == 0) { h2 = p; if (jr > t && st[t] == st[jr]) { long d = pos[jr] - p, k = p - 1; for (; k >= mr[t]; k--) { c++; if (b[k] != tr_r[k + d]) break; } if (k < mr[t] && d > 0) { res = 2; break; } } }
      if (p < l2 || t == 0) { l2 = p; if (jl > t && st[t] == st[jl]) { long d = p - pos[jl], k = p + 1; for (; k <= ml[t]; k++) { c++; if (b[k] != tr_l[k - d]) break; } if (k > ml[t] && d > 0) { res = 3; break; } } }
      int s = b[p]; tr_t x = tr[2 * q + s]; b[p] = x & 1; p += (x & 2) ? 1 : -1; q = x >> 2; c++; }
    free(mr); free(ml); }
end: *cost = c; free(a); free(b); free(fin); free(pos); free(st); free(tr_r); free(tr_l); return res;
}

// ---------------------------------------------------------------- the check: is the automaton's picture of the machine closed and free of a stop?
// Nodes (p, c): p = (class a of the left half, state q, symbol s under the head); c = what lies on the right: 0 = empty, else 1 + 2*p' + w = "w was pushed when control became p'".
// Left classes are entered by recorded pushes only (so popping goes back only to classes that were really there). Least fixed point; returns 1 = proof, 0 = the picture reaches a stop.
#define MAXA 256
static int32_t *ws = 0; static size_t wsn = 0;
int closure(const tr_t *tr, int n, const uint8_t *d, int na, long *moves) {
  int P = na * n * 2, C = 2 * P + 1; size_t N = (size_t)P * C, need = N / 32 + 1 + (size_t)C * (C / 32 + 1) + (size_t)C * ((na * n) / 32 + 1); (void)need;
  static uint32_t *seen = 0, *under = 0, *popr = 0; static size_t cs = 0, cu = 0, cp = 0; int uw = C / 32 + 1, pw = na * n / 32 + 1;
  if (cs < N / 32 + 1) { cs = N / 32 + 1; seen = realloc(seen, cs * 4); } if (cu < (size_t)C * uw) { cu = (size_t)C * uw; under = realloc(under, cu * 4); } if (cp < (size_t)C * pw) { cp = (size_t)C * pw; popr = realloc(popr, cp * 4); }
  memset(seen, 0, (N / 32 + 1) * 4); memset(under, 0, (size_t)C * uw * 4); memset(popr, 0, (size_t)C * pw * 4);
  static uint8_t edge[MAXA][2 * MAXA]; for (int a = 0; a < na; a++) memset(edge[a], 0, 2 * na); edge[0][0] = 1;         // edge[to][2*from+symbol]
  if (wsn < N + 1) { wsn = N + 1; ws = realloc(ws, wsn * sizeof *ws); } size_t top = 0; long mv = 0; int ok = 1;
  // pop requests on the left, per class: nodes that moved left from class a (kept as list)
  static int32_t *lp = 0, *lnext = 0; static size_t lpn = 0; static int32_t lhead[MAXA]; if (lpn < N + 1) { lpn = N + 1; lp = realloc(lp, lpn * 4); lnext = realloc(lnext, lpn * 4); } size_t ln = 1; for (int a = 0; a < na; a++) lhead[a] = 0;
#define ADD(pp, cc) do { size_t _k = (size_t)(pp) * C + (cc); mv++; if (!(seen[_k >> 5] >> (_k & 31) & 1)) { seen[_k >> 5] |= 1u << (_k & 31); if (tr[(pp) % (2 * n)] == UNDEF) { ok = 0; goto done; } ws[top++] = (int32_t)_k; } } while (0)
#define UNDER(cc, c0) do { if (!(under[(size_t)(cc) * uw + ((c0) >> 5)] >> ((c0) & 31) & 1)) { under[(size_t)(cc) * uw + ((c0) >> 5)] |= 1u << ((c0) & 31); int _w = ((cc) - 1) & 1; uint32_t *_r = popr + (size_t)(cc) * pw; for (int _i = 0; _i < pw; _i++) for (uint32_t _b = _r[_i]; _b; _b &= _b - 1) { int _x = _i * 32 + __builtin_ctz(_b); ADD(2 * _x + _w, (c0)); } } } while (0)
  ADD(0, 0);
  while (top) {
    int32_t k = ws[--top]; int p = k / C, c = k % C, s = p & 1, q = (p >> 1) % n, a = p / (2 * n); tr_t x = tr[2 * q + s]; int w = x & 1, q2 = x >> 2;
    if (x & 2) {                                                   // right: push w on the left, take the next symbol from the right
      int a2 = d[2 * a + w];
      if (!edge[a2][2 * a + w]) { edge[a2][2 * a + w] = 1; for (int32_t i = lhead[a2]; i; i = lnext[i]) { int32_t k2 = lp[i]; int p2 = k2 / C, c2 = k2 % C; tr_t y = tr[p2 % (2 * n)]; int np = ((a * n + (y >> 2)) << 1) | w; int nc = 1 + 2 * np + (y & 1); ADD(np, nc); UNDER(nc, c2); } }
      int x2 = a2 * n + q2; uint32_t *r = popr + (size_t)c * pw; if (c && !(r[x2 >> 5] >> (x2 & 31) & 1)) { r[x2 >> 5] |= 1u << (x2 & 31); uint32_t *u = under + (size_t)c * uw; for (int i = 0; i < uw; i++) for (uint32_t b = u[i]; b; b &= b - 1) { int c0 = i * 32 + __builtin_ctz(b); ADD(2 * x2 + ((c - 1) & 1), c0); } }
      if (!c) ADD(2 * x2, 0);
    } else {                                                       // left: push w on the right, take the next symbol from the left
      lp[ln] = k; lnext[ln] = lhead[a]; lhead[a] = (int32_t)ln++;
      for (int e = 0; e < 2 * na; e++) if (edge[a][e]) { int np = (((e >> 1) * n + q2) << 1) | (e & 1); int nc = 1 + 2 * np + w; ADD(np, nc); UNDER(nc, c); }
    }
  }
done: *moves += mv; return ok;
}
void mirror(const tr_t *tr, int n, tr_t *o) { for (int i = 0; i < 2 * n; i++) o[i] = tr[i] == UNDEF ? UNDEF : tr[i] ^ 2; }

// ---------------------------------------------------------------- automata with na classes in canonical numbering, d[0][0] = 0, all classes reachable
static void dfarec(uint8_t *d, int na, int i, int mx, uint8_t *out, long cap, long *cnt) {
  if (i == 2 * na) { if (mx == na - 1) { if (out && *cnt < cap) memcpy(out + *cnt * 2 * na, d, 2 * na); (*cnt)++; } return; }
  if ((i >> 1) > mx) return;
  for (int v = 0; v <= (mx + 1 < na ? mx + 1 : na - 1); v++) { d[i] = v; dfarec(d, na, i + 1, v > mx ? v : mx, out, cap, cnt); }
}
long automata(int na, uint8_t *out, long cap) { uint8_t d[64]; long c = 0; d[0] = 0; dfarec(d, na, 1, 0, out, cap, &c); return c; }

// ---------------------------------------------------------------- bulk
void loops_many(const tr_t *m, long nm, int n, long T, int8_t *res, int64_t *cost) { for (long i = 0; i < nm; i++) { long c = 0; res[i] = (int8_t)loops(m + i * 2 * n, T, &c); cost[i] = c; } }
// every machine against every automaton on one side: ok (bytes 0/1) and moves, row by row
void check_many(const tr_t *m, long nm, int n, int side, const uint8_t *d, long nd, int na, uint8_t *ok, int32_t *moves) {
  for (long i = 0; i < nm; i++) { tr_t t[2 * MAXQ]; if (side) mirror(m + i * 2 * n, n, t); else memcpy(t, m + i * 2 * n, 2 * n); for (long j = 0; j < nd; j++) { long c = 0; ok[i * nd + j] = (uint8_t)closure(t, n, d + j * 2 * na, na, &c); moves[i * nd + j] = (int32_t)c; } }
}
long run_one(const tr_t *tr, long T, int *q, int *s) { uint8_t *t = malloc(2 * T + 3); long r = run(tr, T, t, q, s); free(t); return r; }

// ---------------------------------------------------------------- random walk down the same tree: at every undefined move met, one of the allowed definitions, uniformly; ends at a problem (no stop within T) or at a stopping machine
// kind 0 = problem, else the steps until it stops; logw = log2 of 1/probability of the walk (for weighting)
static uint64_t xs; static uint64_t rnd(void) { xs ^= xs << 13; xs ^= xs >> 7; xs ^= xs << 17; return xs * 0x2545F4914F6CDD1DULL; }
void sample(int n, long T, uint64_t seed, long count, int8_t *out, int32_t *kind, float *logw) {
  xs = seed * 0x9E3779B97F4A7C15ULL + 1; uint8_t *tape = malloc(2 * T + 3);
  for (long i = 0; i < count; i++) { tr_t *tr = out + i * 2 * n; memset(tr, UNDEF, 2 * n); tr[0] = 1 | 1 << 1 | 1 << 2; int used = 2; double lw = 0;
    for (;;) { int hq, hs; long t = run(tr, T, tape, &hq, &hs); if (t < 0) { kind[i] = 0; break; } int und = 0; for (int k = 0; k < 2 * n; k++) und += tr[k] == UNDEF; if (und <= 1) { kind[i] = (int32_t)(t + 1); break; }
      int top = used < n ? used : n - 1, c = 4 * (top + 1), r = (int)(rnd() >> 33) % c; int nx = r >> 2; tr[2 * hq + hs] = r & 3; tr[2 * hq + hs] |= nx << 2; if (nx == used) used++; lw += __builtin_log2(c); }
    logw[i] = (float)lw; }
  free(tape);
}

// ---------------------------------------------------------------- whole branches: all partial machines with exactly `depth` moves defined that run into an undefined move, and everything below one of them
typedef struct { int n, depth; long T, cap, cnt; uint8_t *tape; int8_t *out; } Nd;
static void ndrec(Nd *e, tr_t *tr, int used, int depth) {
  int hq, hs; long t = run(tr, e->T, e->tape, &hq, &hs); if (t < 0) return; if (depth == e->depth) { if (e->out && e->cnt < e->cap) memcpy(e->out + e->cnt * 2 * e->n, tr, 2 * e->n); e->cnt++; return; }
  int top = used < e->n ? used : e->n - 1; for (int nx = 0; nx <= top; nx++) for (int k = 0; k < 4; k++) { tr[2 * hq + hs] = k | nx << 2; ndrec(e, tr, nx == used ? used + 1 : used, depth + 1); } tr[2 * hq + hs] = UNDEF;
}
long nodes_at(int n, long T, int depth, int8_t *out, long cap) { Nd e = {n, depth, T, cap, 0, malloc(2 * T + 3), out}; tr_t tr[2 * MAXQ]; memset(tr, UNDEF, sizeof tr); tr[0] = 1 | 1 << 1 | 1 << 2; ndrec(&e, tr, 2, 1); free(e.tape); return e.cnt; }
// everything below one node; stats as in list_machines
void list_below(const int8_t *node, int n, long T, int8_t *out, long cap, long *stats) {
  En e; memset(&e, 0, sizeof e); e.n = n; e.T = T; e.tape = malloc(2 * T + 3); e.out = out; e.cap = cap; e.depth_branch = -1; int32_t *b = out ? malloc(cap * sizeof *b) : 0; e.branch = b; tr_t tr[2 * MAXQ]; memset(tr, UNDEF, sizeof tr); memcpy(tr, node, 2 * n);
  int used = 0, d = 0; for (int i = 0; i < 2 * n; i++) if (tr[i] != UNDEF) { d++; if ((tr[i] >> 2) + 1 > used) used = (tr[i] >> 2) + 1; if (i / 2 + 1 > used) used = i / 2 + 1; }
  rec(&e, tr, used, d, 0); stats[0] = e.nout; stats[1] = e.nstop; stats[2] = e.nnode; stats[3] = e.maxt; free(e.tape); free(b);
}

// ---------------------------------------------------------------- search for an automaton without memory: a move of the automaton is chosen only when the machine asks for it, and a choice whose picture already reaches a stop is dropped with everything below it
// Facts are added step by step and taken back through a trail, so nothing is computed twice inside one search. Counted: moves (every fact offered) and tries (every choice).
#define LK 16
typedef struct { const tr_t *tr; int n, K, P, C, uw, pw, used, fail, vorder, korder; long mv, tries, budget; int8_t d[2 * LK]; uint32_t *seen, *under, *popr; uint8_t edge[LK][2 * LK];
  int32_t *ws; size_t top; int32_t *ln_k, *ln_x; int32_t lh[LK]; int32_t ln; int32_t *wn_k, *wn_x; int32_t wh[2 * LK]; int32_t wn; int64_t *trail; size_t nt, ct; const int32_t *pol; long npol; } Lz;
static void tpush(Lz *z, int type, int64_t v) { if (z->nt == z->ct) { z->ct = z->ct * 2 + 1024; z->trail = realloc(z->trail, z->ct * sizeof *z->trail); } z->trail[z->nt++] = v << 3 | type; }
static inline void ladd(Lz *z, int p, int c) { size_t k = (size_t)p * z->C + c; z->mv++; if (z->seen[k >> 5] >> (k & 31) & 1) return; z->seen[k >> 5] |= 1u << (k & 31); tpush(z, 0, k); if (z->tr[p % (2 * z->n)] == UNDEF) { z->fail = 1; return; } z->ws[z->top++] = (int32_t)k; }
static void lunder(Lz *z, int c, int c0) { uint32_t *u = &z->under[(size_t)c * z->uw + (c0 >> 5)]; if (*u >> (c0 & 31) & 1) return; *u |= 1u << (c0 & 31); tpush(z, 1, (int64_t)c * z->C + c0); int w = (c - 1) & 1; uint32_t *r = z->popr + (size_t)c * z->pw; for (int i = 0; i < z->pw; i++) for (uint32_t b = r[i]; b; b &= b - 1) ladd(z, 2 * (i * 32 + __builtin_ctz(b)) + w, c0); }
static void lright(Lz *z, int32_t k) {   // the move to the right of node k, whose automaton move is defined
  int p = k / z->C, c = k % z->C, n = z->n, a = p / (2 * n); tr_t x = z->tr[p % (2 * n)]; int w = x & 1, q2 = x >> 2, a2 = z->d[2 * a + w];
  if (!z->edge[a2][2 * a + w]) { z->edge[a2][2 * a + w] = 1; tpush(z, 3, a2 * 2 * LK + 2 * a + w);
    for (int32_t i = z->lh[a2]; i; i = z->ln_x[i]) { int32_t k2 = z->ln_k[i]; int p2 = k2 / z->C, c2 = k2 % z->C; tr_t y = z->tr[p2 % (2 * n)]; int np = ((a * n + (y >> 2)) << 1) | w, nc = 1 + 2 * np + (y & 1); ladd(z, np, nc); lunder(z, nc, c2); } }
  int x2 = a2 * n + q2; if (!c) { ladd(z, 2 * x2, 0); return; }
  uint32_t *r = &z->popr[(size_t)c * z->pw + (x2 >> 5)]; if (*r >> (x2 & 31) & 1) return; *r |= 1u << (x2 & 31); tpush(z, 2, (int64_t)c * (z->pw * 32) + x2);
  uint32_t *u = z->under + (size_t)c * z->uw; for (int i = 0; i < z->uw; i++) for (uint32_t b = u[i]; b; b &= b - 1) ladd(z, 2 * x2 + ((c - 1) & 1), i * 32 + __builtin_ctz(b));
}
static void lprop(Lz *z) {
  while (z->top && !z->fail) { int32_t k = z->ws[--z->top]; int p = k / z->C, c = k % z->C, n = z->n, a = p / (2 * n); tr_t x = z->tr[p % (2 * n)];
    if (x & 2) { int key = 2 * a + (x & 1); if (z->d[key] < 0) { z->wn_k[z->wn] = k; z->wn_x[z->wn] = z->wh[key]; z->wh[key] = z->wn++; tpush(z, 5, key); } else lright(z, k); }
    else { z->ln_k[z->ln] = k; z->ln_x[z->ln] = z->lh[a]; z->lh[a] = z->ln++; tpush(z, 4, a); int w = x & 1, q2 = x >> 2; for (int e = 0; e < 2 * z->K; e++) if (z->edge[a][e]) { int np = (((e >> 1) * n + q2) << 1) | (e & 1), nc = 1 + 2 * np + w; ladd(z, np, nc); lunder(z, nc, c); } } }
  z->top = 0;
}
static void lundo(Lz *z, size_t mark) { while (z->nt > mark) { int64_t t = z->trail[--z->nt], v = t >> 3; switch (t & 7) { case 0: z->seen[v >> 5] &= ~(1u << (v & 31)); break; case 1: { int c = v / z->C, c0 = v % z->C; z->under[(size_t)c * z->uw + (c0 >> 5)] &= ~(1u << (c0 & 31)); break; } case 2: { int m = z->pw * 32, c = v / m, x2 = v % m; z->popr[(size_t)c * z->pw + (x2 >> 5)] &= ~(1u << (x2 & 31)); break; } case 3: z->edge[v / (2 * LK)][v % (2 * LK)] = 0; break; case 4: z->ln--; z->lh[v] = z->ln_x[z->ln]; break; case 5: z->wn--; z->wh[v] = z->wn_x[z->wn]; break; } } }
static int ldfs(Lz *z) {   // 1 found, 0 none below, -1 budget
  int key = -1; if (z->korder == 0) { for (int k = 0; k < 2 * z->used; k++) if (z->d[k] < 0 && z->wh[k]) { key = k; break; } } else { int best = 0; for (int k = 0; k < 2 * z->used; k++) if (z->d[k] < 0 && z->wh[k]) { int c = 0; for (int32_t i = z->wh[k]; i; i = z->wn_x[i]) c++; if (c > best) best = c, key = k; } }
  if (key < 0) return 1;
  int nv = z->used + (z->used < z->K);
  for (int i = 0; i < nv; i++) { int v = z->vorder == 0 ? i : z->vorder == 1 ? nv - 1 - i : (nv > z->used ? (i == 0 ? z->used : i - 1) : i);
    if (z->mv > z->budget) return -1; z->tries++; size_t mark = z->nt; int u0 = z->used; z->d[key] = v; if (v == z->used) z->used++; z->fail = 0; z->top = 0;
    for (int32_t j = z->wh[key]; j && !z->fail; j = z->wn_x[j]) lright(z, z->wn_k[j]);
    lprop(z); int r = z->fail ? 0 : ldfs(z); if (r) return r; lundo(z, mark); z->used = u0; z->d[key] = -1; z->fail = 0; }
  return 0;
}
static void linit(Lz *z, const tr_t *tr, int n, int K) {
  z->tr = tr; z->n = n; z->K = K; z->P = K * n * 2; z->C = 2 * z->P + 1; z->uw = z->C / 32 + 1; z->pw = K * n / 32 + 1; size_t N = (size_t)z->P * z->C; z->seen = calloc(N / 32 + 1, 4); z->under = calloc((size_t)z->C * z->uw, 4); z->popr = calloc((size_t)z->C * z->pw, 4); memset(z->edge, 0, sizeof z->edge); z->edge[0][0] = 1;
  z->ws = malloc((N + 1) * 4); z->ln_k = malloc((N + 1) * 4); z->ln_x = malloc((N + 1) * 4); z->wn_k = malloc((N + 1) * 4); z->wn_x = malloc((N + 1) * 4); memset(z->lh, 0, sizeof z->lh); memset(z->wh, 0, sizeof z->wh); z->ln = z->wn = 1; z->trail = 0; z->nt = z->ct = 0; z->top = 0; z->fail = 0; memset(z->d, -1, sizeof z->d); z->d[0] = 0; z->used = 1; }
static void lfree(Lz *z) { free(z->seen); free(z->under); free(z->popr); free(z->ws); free(z->ln_k); free(z->ln_x); free(z->wn_k); free(z->wn_x); free(z->trail); }
// one level: at most K classes. returns 1 found (d filled, -1 = never asked for), 0 = none exists, -1 = budget. stats: moves, tries
int lazy(const tr_t *tr, int n, int K, int vorder, int korder, long budget, int8_t *d, long *stats) {
  Lz z; linit(&z, tr, n, K); z.vorder = vorder; z.korder = korder; z.mv = z.tries = 0; z.budget = budget; ladd(&z, 0, 0); lprop(&z); int r = z.fail ? 0 : ldfs(&z); memcpy(d, z.d, 2 * K); stats[0] += z.mv; stats[1] += z.tries; lfree(&z); return r; }
// small levels first, both sides at each level. out: side, classes, moves, tries, d
void lazy_many(const tr_t *m, long nm, int n, int Kmax, int vorder, int korder, long budget, int8_t *res, int64_t *cost, int8_t *dout) {
  for (long i = 0; i < nm; i++) { tr_t mi[2 * MAXQ]; mirror(m + i * 2 * n, n, mi); long st[2] = {0, 0}; res[3 * i] = 0; memset(dout + i * 2 * LK, -1, 2 * LK);
    for (int K = 1; K <= Kmax && !res[3 * i]; K++) for (int s = 0; s < 2; s++) { int r = lazy(s ? mi : m + i * 2 * n, n, K, vorder, korder, budget - st[0], dout + i * 2 * LK, st); if (r) { res[3 * i] = r; res[3 * i + 1] = s; res[3 * i + 2] = K; break; } }
    cost[2 * i] = st[0]; cost[2 * i + 1] = st[1]; } }
