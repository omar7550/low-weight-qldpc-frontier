/*
 * Exact infinite-group branch-and-bound verifier over the free 2-step nilpotent
 * quotient N_2(K) = pi_1(K) / gamma_3(pi_1(K)) for T. Keller's 6 x 14 weight-6
 * pair-partition template tkm_d.
 *
 * Uses exact depth-splitting across all 14 root columns col = 0..13 with sparse
 * hash-table reset so all worker threads stay balanced while preserving
 * bit-for-bit identical per-level and total node counts against Phase K in
 * unsplit mode (split_depth = 0) for w = 1..22, and records explicit N_2(K)
 * witnesses whenever any cluster is found.
 *
 * Build:
 *   cc -std=c11 -O3 -march=native -Wall -Wextra -Werror -DNDEBUG -pthread \
 *      scripts/verify_tkm_d_n2k_phasel.c -o verify_tkm_d_n2k_phasel
 *
 * Usage:
 *   ./verify_tkm_d_n2k_phasel <Z|X> <minw> <maxw> [threads=10] [split_depth=4]
 */

#define _POSIX_C_SOURCE 200809L
#include <limits.h>
#include <pthread.h>
#include <stdatomic.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>

typedef struct {
  int16_t v0, v1, v2, v3, a3, a4, a5;
  uint8_t idx, t2;
} Key;

typedef struct {
  int col;
  int v0, v1, v2, v3, a3, a4, a5, t2;
} EdgeEnt;

static const EdgeEnt TX[6][6] = {
  {{0, 0, 0, 0, 0, 0, 0, 0, 0}, {1, 0, 0, 0, 0, 0, 0, 0, 0}, {2, 0, 0, 0, 0, 0, 0, 0, 0}, {6, 0, 0, 0, 0, 0, 0, 0, 0}, {10, 0, 0, 0, 0, 0, 0, 0, 0}, {12, 0, 0, 0, 0, 0, 0, 0, 0}},
  {{0, 0, 0, 0, 0, 0, 0, 0, 0}, {2, 0, 0, -1, 0, 0, 0, 0, 0}, {3, 0, 0, 0, 0, 0, 0, 0, 0}, {4, 0, 0, 0, 0, 0, 0, 0, 0}, {8, 0, 0, 0, 0, 0, 0, 0, 0}, {13, 0, 0, 0, 0, 0, 0, 0, 0}},
  {{1, 0, 0, 0, 0, 0, 0, 0, 0}, {2, 0, -1, 0, 0, 0, 0, 0, 0}, {4, -1, -1, 1, 0, 0, 0, 0, 0}, {5, 0, 0, 0, 0, 0, 0, 0, 0}, {7, 0, 0, 0, 0, 0, 0, 0, 0}, {8, 0, 1, 2, -1, 0, 0, -1, 0}},
  {{3, 0, 3, 2, -1, 0, 0, -1, 0}, {4, -1, -1, 1, 0, 0, 2, -2, 1}, {6, 0, 0, 0, 0, 0, 0, 0, 0}, {7, 0, 1, 0, 0, 0, 0, 0, 0}, {9, 0, 3, 2, -1, 0, 0, -1, 0}, {10, -1, 0, 0, 0, 0, 2, -2, 1}},
  {{5, 0, -1, -1, 1, 0, -1, 0, 0}, {6, 0, 0, 0, 0, 0, 0, 0, 0}, {7, 0, 0, -1, 0, 0, 0, 0, 0}, {11, 0, -1, -1, 1, 0, -1, 0, 0}, {12, -1, -2, -1, 1, 1, 0, 1, 1}, {13, 0, 0, 0, 0, 0, 0, 0, 0}},
  {{8, 1, 1, 1, -1, 0, 0, 0, 1}, {9, 1, 1, 0, 0, 0, 0, 1, 0}, {10, 0, 0, 0, 0, 0, 0, 0, 0}, {11, 1, 1, 0, 0, 0, 0, 1, 0}, {12, 0, -1, 0, 0, 0, 0, 0, 0}, {13, 1, -1, 0, 0, 0, -2, 1, 1}}
};

static const EdgeEnt TZ[6][6] = {
  {{0, 0, 0, 0, 0, 0, 0, 0, 0}, {1, 0, 0, 0, 0, 0, 0, 0, 0}, {3, 0, 0, 0, 0, 0, 0, 0, 0}, {5, 0, 0, 0, 0, 0, 0, 0, 0}, {9, 0, 0, 0, 0, 0, 0, 0, 0}, {11, 0, 0, 0, 0, 0, 0, 0, 0}},
  {{0, 0, 0, 0, 0, 0, 0, 0, 0}, {4, 0, 0, 0, 0, 0, 0, 0, 0}, {8, 1, 2, 1, -1, 0, 0, 1, 1}, {9, 1, 4, 1, -1, 0, 0, 3, 0}, {12, 0, 0, 0, 0, 0, 0, 0, 0}, {13, 1, 2, 1, -1, 0, 0, 1, 1}},
  {{0, 0, 0, 0, 0, 0, 0, 0, 0}, {6, 0, 0, 0, 0, 0, 0, 0, 0}, {10, -1, 0, 0, 0, 0, 2, -2, 1}, {11, 0, 1, 0, 0, 0, 2, -1, 1}, {12, -1, 0, 0, 0, 0, 2, -2, 1}, {13, 0, 0, 0, 0, 0, 0, 0, 0}},
  {{1, 0, 0, 0, 0, 0, 0, 0, 0}, {2, 0, 0, 0, 0, 0, 0, 0, 0}, {3, 0, 2, 2, -1, 0, 0, -1, 0}, {7, 0, 0, 0, 0, 0, 0, 0, 0}, {8, 0, 2, 2, -1, 0, 0, -1, 0}, {13, 0, 0, 1, 0, 0, 0, 0, 0}},
  {{1, 0, 0, 0, 0, 0, 0, 0, 0}, {2, 0, -1, 0, 0, 0, 0, 0, 0}, {4, 0, -1, 1, 0, 0, 0, 0, 0}, {5, 1, 0, 0, 0, 0, 0, 0, 0}, {10, 0, 0, 0, 0, 0, 0, 0, 0}, {12, 0, -1, 0, 0, 0, 0, 0, 0}},
  {{2, 0, 0, 0, 0, 0, 0, 0, 0}, {5, 0, -1, -1, 1, 0, -1, 0, 0}, {6, 0, 0, 0, 0, 0, 0, 0, 0}, {7, 0, 1, 0, 0, 0, 0, 0, 0}, {8, 0, 0, 1, 0, 0, 0, 0, 0}, {11, 0, 0, 0, 1, 0, 0, 0, 0}}
};

static inline int16_t checked_i16(int64_t v, const char *ctx) {
  if (v < INT16_MIN || v > INT16_MAX) {
    fprintf(stderr, "FATAL: int16 overflow in %s: %lld\n", ctx, (long long)v);
    fflush(stderr);
    _exit(4);
  }
  return (int16_t)v;
}

static inline Key g_mul(Key a, Key b, uint8_t out_idx) {
  int64_t v0 = (int64_t)a.v0 + b.v0;
  int64_t v1 = (int64_t)a.v1 + b.v1;
  int64_t v2 = (int64_t)a.v2 + b.v2;
  int64_t v3 = (int64_t)a.v3 + b.v3;
  int64_t dc01 = -(int64_t)a.v1 * b.v0;
  int64_t dc02 = -(int64_t)a.v2 * b.v0;
  int64_t dc03 = -(int64_t)a.v3 * b.v0;
  int64_t dc12 = -(int64_t)a.v2 * b.v1;
  int64_t dc13 = -(int64_t)a.v3 * b.v1;
  int64_t dc23 = -(int64_t)a.v3 * b.v2;
  int64_t da3 = dc03;
  int64_t da4 = dc12 - 2 * dc02;
  int64_t da2 = dc23 - dc02;
  int64_t da5 = (dc13 - dc01) - da2;
  uint8_t dt2 = (uint8_t)((uint64_t)da2 & 1u);
  Key r = {
    checked_i16(v0, "g_mul.v0"), checked_i16(v1, "g_mul.v1"),
    checked_i16(v2, "g_mul.v2"), checked_i16(v3, "g_mul.v3"),
    checked_i16((int64_t)a.a3 + b.a3 + da3, "g_mul.a3"),
    checked_i16((int64_t)a.a4 + b.a4 + da4, "g_mul.a4"),
    checked_i16((int64_t)a.a5 + b.a5 + da5, "g_mul.a5"),
    out_idx, (uint8_t)((a.t2 ^ b.t2 ^ dt2) & 1u)
  };
  return r;
}

static inline Key g_inv(Key a) {
  int64_t dc01 = -(int64_t)a.v1 * a.v0;
  int64_t dc02 = -(int64_t)a.v2 * a.v0;
  int64_t dc03 = -(int64_t)a.v3 * a.v0;
  int64_t dc12 = -(int64_t)a.v2 * a.v1;
  int64_t dc13 = -(int64_t)a.v3 * a.v1;
  int64_t dc23 = -(int64_t)a.v3 * a.v2;
  int64_t da3 = dc03;
  int64_t da4 = dc12 - 2 * dc02;
  int64_t da2 = dc23 - dc02;
  int64_t da5 = (dc13 - dc01) - da2;
  uint8_t dt2 = (uint8_t)((uint64_t)da2 & 1u);
  Key r = {
    checked_i16(-(int64_t)a.v0, "g_inv.v0"), checked_i16(-(int64_t)a.v1, "g_inv.v1"),
    checked_i16(-(int64_t)a.v2, "g_inv.v2"), checked_i16(-(int64_t)a.v3, "g_inv.v3"),
    checked_i16(-(int64_t)a.a3 + da3, "g_inv.a3"),
    checked_i16(-(int64_t)a.a4 + da4, "g_inv.a4"),
    checked_i16(-(int64_t)a.a5 + da5, "g_inv.a5"),
    0, (uint8_t)((a.t2 ^ dt2) & 1u)
  };
  return r;
}

static inline Key ent_key(EdgeEnt e) {
  if (e.col < 0 || e.col >= 14 || (e.t2 != 0 && e.t2 != 1)) {
    fprintf(stderr, "FATAL: invalid EdgeEnt col=%d t2=%d\n", e.col, e.t2);
    fflush(stderr);
    _exit(4);
  }
  Key k = {
    checked_i16(e.v0, "ent_key.v0"), checked_i16(e.v1, "ent_key.v1"),
    checked_i16(e.v2, "ent_key.v2"), checked_i16(e.v3, "ent_key.v3"),
    checked_i16(e.a3, "ent_key.a3"), checked_i16(e.a4, "ent_key.a4"),
    checked_i16(e.a5, "ent_key.a5"), (uint8_t)e.col, (uint8_t)e.t2
  };
  return k;
}

static inline uint64_t hash_key(Key k) {
  uint64_t a, b;
  memcpy(&a, &k, 8);
  memcpy(&b, ((const uint8_t *)&k) + 8, 8);
  uint64_t h = a ^ (b * 0x9e3779b97f4a7c15ULL);
  h ^= h >> 30;
  h *= 0xbf58476d1ce4e5b9ULL;
  h ^= h >> 27;
  h *= 0x94d049bb133111ebULL;
  return h ^ (h >> 31);
}

#define Q_HT_BITS 24
#define Q_HT_SIZE (1u << Q_HT_BITS)
#define Q_HT_MASK (Q_HT_SIZE - 1u)
#define C_HT_BITS 22
#define C_HT_SIZE (1u << C_HT_BITS)
#define C_HT_MASK (C_HT_SIZE - 1u)
#define S_HT_BITS 22
#define S_HT_SIZE (1u << S_HT_BITS)
#define S_HT_MASK (S_HT_SIZE - 1u)
#define MAXQ 10000000
#define MAXC 2600000
#define MAXS 2600000
#define MAXWT 32
#define MAX_SAVED_WITS 32
#define MAX_TASK_TRAIL 256
#define MAX_TASK_UNSAT 64
#define UNSAT_CAP 256
#define TRAIL_CAP 4096
#define PROPQ_CAP 4096

typedef struct {
  int wt;
  Key qubits[MAXWT];
} SavedWit;

typedef struct {
  int col;
  int ntrail;
  int nun;
  Key trail_key[MAX_TASK_TRAIL];
  uint8_t trail_k[MAX_TASK_TRAIL];
  Key unsat_key[MAX_TASK_UNSAT];
} SplitTask;

typedef struct {
  int side_is_Z, wmax, split_depth;
  Key q_keys[MAXQ];
  uint32_t q_ht[Q_HT_SIZE];
  uint32_t q_ht_pos[MAXQ];
  uint8_t q_exp[MAXQ], qc_len[MAXQ], qs_len[MAXQ];
  int qc[MAXQ][4], qs[MAXQ][4], nq;
  Key c_keys[MAXC];
  uint32_t c_ht[C_HT_SIZE];
  uint32_t c_ht_pos[MAXC];
  int cq[MAXC][6], nc;
  Key s_keys[MAXS];
  uint32_t s_ht[S_HT_SIZE];
  uint32_t s_ht_pos[MAXS];
  int sq[MAXS][6], ns;
  uint8_t inP[MAXQ], ex[MAXQ], syn[MAXC];
  int8_t avail[MAXC];
  uint8_t s_hit[MAXS], unsatPos[MAXC];
  int unsatList[UNSAT_CAP], nun;
  int Pq[MAXWT], np, trail_q[TRAIL_CAP], ntrail;
  uint8_t trail_k[TRAIL_CAP];
  int chk_q[PROPQ_CAP], chk_qh, chk_qt, stab_q[PROPQ_CAP], stab_qh, stab_qt;
  uint32_t pack_stamp[MAXQ], cur_stamp;
  uint64_t nodes;
  int found_count, min_col_forbidden;
  int n_saved;
  SavedWit saved[MAX_SAVED_WITS];
  SplitTask *tasks;
  size_t ntasks, captasks;
} Ctx;

static int col_c_len[2][14], col_c_row[2][14][4], row_col[2][6][6];
static Key col_c_inv[2][14][4], row_e[2][6][6];

static void init_tables(void) {
  for (int side = 0; side < 2; side++) {
    const EdgeEnt (*M)[6] = (side == 0) ? TX : TZ;
    for (int i = 0; i < 6; i++) {
      for (int j = 0; j < 6; j++) {
        int col = M[i][j].col;
        if (col < 0 || col >= 14 || col_c_len[side][col] >= 4) {
          fprintf(stderr, "FATAL: invalid table column %d\n", col);
          fflush(stderr);
          _exit(4);
        }
        row_col[side][i][j] = col;
        Key ek = ent_key(M[i][j]);
        row_e[side][i][j] = ek;
        int p = col_c_len[side][col]++;
        col_c_row[side][col][p] = i;
        col_c_inv[side][col][p] = g_inv(ek);
      }
    }
  }
}

static int intern_q(Ctx *c, Key k) {
  uint32_t h = (uint32_t)(hash_key(k) & Q_HT_MASK);
  while (c->q_ht[h]) {
    int id = (int)(c->q_ht[h] - 1);
    if (memcmp(&c->q_keys[id], &k, sizeof(Key)) == 0) return id;
    h = (h + 1) & Q_HT_MASK;
  }
  if (c->nq >= MAXQ) {
    fprintf(stderr, "FATAL: MAXQ overflow\n");
    fflush(stderr);
    _exit(3);
  }
  int id = c->nq++;
  c->q_keys[id] = k;
  c->q_ht[h] = (uint32_t)(id + 1);
  c->q_ht_pos[id] = h;
  if (k.idx < c->min_col_forbidden) c->ex[id] = 1;
  return id;
}

static int intern_c(Ctx *c, Key k) {
  uint32_t h = (uint32_t)(hash_key(k) & C_HT_MASK);
  while (c->c_ht[h]) {
    int id = (int)(c->c_ht[h] - 1);
    if (memcmp(&c->c_keys[id], &k, sizeof(Key)) == 0) return id;
    h = (h + 1) & C_HT_MASK;
  }
  if (c->nc >= MAXC) {
    fprintf(stderr, "FATAL: MAXC overflow\n");
    fflush(stderr);
    _exit(3);
  }
  int id = c->nc++;
  c->c_keys[id] = k;
  c->c_ht[h] = (uint32_t)(id + 1);
  c->c_ht_pos[id] = h;
  int cside = c->side_is_Z ? 0 : 1, r = k.idx, av = 0;
  for (int j = 0; j < 6; j++) {
    int qid = intern_q(c, g_mul(k, row_e[cside][r][j], (uint8_t)row_col[cside][r][j]));
    c->cq[id][j] = qid;
    if (!c->inP[qid] && !c->ex[qid]) av++;
  }
  c->avail[id] = (int8_t)av;
  return id;
}

static int intern_s(Ctx *c, Key k) {
  uint32_t h = (uint32_t)(hash_key(k) & S_HT_MASK);
  while (c->s_ht[h]) {
    int id = (int)(c->s_ht[h] - 1);
    if (memcmp(&c->s_keys[id], &k, sizeof(Key)) == 0) return id;
    h = (h + 1) & S_HT_MASK;
  }
  if (c->ns >= MAXS) {
    fprintf(stderr, "FATAL: MAXS overflow\n");
    fflush(stderr);
    _exit(3);
  }
  int id = c->ns++;
  c->s_keys[id] = k;
  c->s_ht[h] = (uint32_t)(id + 1);
  c->s_ht_pos[id] = h;
  int oside = c->side_is_Z ? 1 : 0, r = k.idx;
  for (int j = 0; j < 6; j++) {
    c->sq[id][j] = intern_q(c, g_mul(k, row_e[oside][r][j], (uint8_t)row_col[oside][r][j]));
  }
  return id;
}

static inline void ensure_q_expanded(Ctx *c, int q) {
  if (c->q_exp[q]) return;
  c->q_exp[q] = 1;
  Key qk = c->q_keys[q];
  int col = qk.idx, cside = c->side_is_Z ? 0 : 1, oside = 1 - cside;
  int deg = col_c_len[cside][col];
  c->qc_len[q] = (uint8_t)deg;
  for (int t = 0; t < deg; t++) {
    c->qc[q][t] = intern_c(c, g_mul(qk, col_c_inv[cside][col][t], (uint8_t)col_c_row[cside][col][t]));
  }
  int sdeg = col_c_len[oside][col];
  c->qs_len[q] = (uint8_t)sdeg;
  for (int t = 0; t < sdeg; t++) {
    c->qs[q][t] = intern_s(c, g_mul(qk, col_c_inv[oside][col][t], (uint8_t)col_c_row[oside][col][t]));
  }
}

static inline void ctx_flip(Ctx *c, int ch) {
  c->syn[ch] ^= 1u;
  if (c->syn[ch]) {
    if (c->nun >= UNSAT_CAP) {
      fprintf(stderr, "FATAL: unsatList overflow (%d >= %d)\n", c->nun, UNSAT_CAP);
      fflush(stderr);
      _exit(4);
    }
    c->unsatPos[ch] = (uint8_t)c->nun;
    c->unsatList[c->nun++] = ch;
  } else {
    if (c->nun <= 0) {
      fprintf(stderr, "FATAL: unsatList underflow\n");
      fflush(stderr);
      _exit(4);
    }
    int p = c->unsatPos[ch], last = c->unsatList[--c->nun];
    c->unsatList[p] = last;
    c->unsatPos[last] = (uint8_t)p;
  }
}

static inline void raw_addq(Ctx *c, int q) {
  ensure_q_expanded(c, q);
  if (c->np >= MAXWT) {
    fprintf(stderr, "FATAL: Pq overflow (%d >= %d)\n", c->np, MAXWT);
    fflush(stderr);
    _exit(4);
  }
  c->inP[q] = 1;
  c->Pq[c->np++] = q;
  for (int t = 0; t < c->qc_len[q]; t++) {
    int ch = c->qc[q][t];
    c->avail[ch]--;
    ctx_flip(c, ch);
  }
  for (int t = 0; t < c->qs_len[q]; t++) c->s_hit[c->qs[q][t]]++;
}

static inline void raw_remq(Ctx *c, int q) {
  if (c->np <= 0) {
    fprintf(stderr, "FATAL: Pq underflow\n");
    fflush(stderr);
    _exit(4);
  }
  c->inP[q] = 0;
  c->np--;
  for (int t = 0; t < c->qc_len[q]; t++) {
    int ch = c->qc[q][t];
    c->avail[ch]++;
    ctx_flip(c, ch);
  }
  for (int t = 0; t < c->qs_len[q]; t++) c->s_hit[c->qs[q][t]]--;
}

static inline void raw_ex_set(Ctx *c, int q) {
  ensure_q_expanded(c, q);
  c->ex[q] = 1;
  for (int t = 0; t < c->qc_len[q]; t++) c->avail[c->qc[q][t]]--;
}

static inline void raw_ex_clear(Ctx *c, int q) {
  c->ex[q] = 0;
  for (int t = 0; t < c->qc_len[q]; t++) c->avail[c->qc[q][t]]++;
}

static int assign_addq(Ctx *c, int q) {
  if (c->inP[q]) return 1;
  if (c->ex[q] || c->np >= c->wmax) return 0;
  if (c->ntrail >= TRAIL_CAP) {
    fprintf(stderr, "FATAL: trail overflow in assign_addq (%d >= %d)\n", c->ntrail, TRAIL_CAP);
    fflush(stderr);
    _exit(4);
  }
  c->trail_q[c->ntrail] = q;
  c->trail_k[c->ntrail++] = 1;
  raw_addq(c, q);
  for (int t = 0; t < c->qc_len[q]; t++) {
    int ch = c->qc[q][t], av = c->avail[ch];
    if (av == 0 && c->syn[ch]) return 0;
    if (av == 1) {
      if (c->chk_qt >= PROPQ_CAP) {
        fprintf(stderr, "FATAL: chk_q overflow in assign_addq (%d >= %d)\n", c->chk_qt, PROPQ_CAP);
        fflush(stderr);
        _exit(4);
      }
      c->chk_q[c->chk_qt++] = ch;
    }
  }
  for (int t = 0; t < c->qs_len[q]; t++) {
    int sr = c->qs[q][t];
    if (c->s_hit[sr] > 3) return 0;
    if (c->s_hit[sr] == 3) {
      if (c->stab_qt >= PROPQ_CAP) {
        fprintf(stderr, "FATAL: stab_q overflow in assign_addq (%d >= %d)\n", c->stab_qt, PROPQ_CAP);
        fflush(stderr);
        _exit(4);
      }
      c->stab_q[c->stab_qt++] = sr;
    }
  }
  return 1;
}

static int assign_ex(Ctx *c, int q) {
  if (c->ex[q]) return 1;
  if (c->inP[q]) return 0;
  if (c->ntrail >= TRAIL_CAP) {
    fprintf(stderr, "FATAL: trail overflow in assign_ex (%d >= %d)\n", c->ntrail, TRAIL_CAP);
    fflush(stderr);
    _exit(4);
  }
  c->trail_q[c->ntrail] = q;
  c->trail_k[c->ntrail++] = 2;
  raw_ex_set(c, q);
  for (int t = 0; t < c->qc_len[q]; t++) {
    int ch = c->qc[q][t], av = c->avail[ch];
    if (av == 0 && c->syn[ch]) return 0;
    if (av == 1) {
      if (c->chk_qt >= PROPQ_CAP) {
        fprintf(stderr, "FATAL: chk_q overflow in assign_ex (%d >= %d)\n", c->chk_qt, PROPQ_CAP);
        fflush(stderr);
        _exit(4);
      }
      c->chk_q[c->chk_qt++] = ch;
    }
  }
  return 1;
}

static int propagate(Ctx *c) {
  while (c->chk_qh < c->chk_qt || c->stab_qh < c->stab_qt) {
    while (c->chk_qh < c->chk_qt) {
      int ch = c->chk_q[c->chk_qh++], av = c->avail[ch];
      if (av == 0) {
        if (c->syn[ch]) return 0;
        continue;
      }
      if (av == 1) {
        int u = -1;
        for (int j = 0; j < 6; j++) {
          int q = c->cq[ch][j];
          if (!c->inP[q] && !c->ex[q]) {
            u = q;
            break;
          }
        }
        if (u < 0) continue;
        if (c->syn[ch]) {
          if (!assign_addq(c, u)) return 0;
        } else {
          if (!assign_ex(c, u)) return 0;
        }
      }
    }
    while (c->stab_qh < c->stab_qt) {
      int sr = c->stab_q[c->stab_qh++];
      if (c->s_hit[sr] > 3) return 0;
      if (c->s_hit[sr] == 3) {
        for (int j = 0; j < 6; j++) {
          int u = c->sq[sr][j];
          if (!c->inP[u] && !c->ex[u] && !assign_ex(c, u)) return 0;
        }
      }
    }
  }
  return 1;
}

static inline void undo_to(Ctx *c, int mark) {
  if (mark < 0 || mark > c->ntrail) {
    fprintf(stderr, "FATAL: invalid undo_to mark=%d ntrail=%d\n", mark, c->ntrail);
    fflush(stderr);
    _exit(4);
  }
  while (c->ntrail > mark) {
    c->ntrail--;
    int q = c->trail_q[c->ntrail];
    if (c->trail_k[c->ntrail] == 1) raw_remq(c, q);
    else raw_ex_clear(c, q);
  }
}

static inline int packing_lb(Ctx *c, int rem) {
  uint32_t st = ++c->cur_stamp;
  if (st == 0) {
    memset(c->pack_stamp, 0, sizeof(uint32_t) * (size_t)c->nq);
    st = ++c->cur_stamp;
  }
  int pack = 0;
  for (int i = 0; i < c->nun; i++) {
    int ch = c->unsatList[i], ok = 1;
    const int *row = c->cq[ch];
    for (int j = 0; j < 6; j++) {
      int q = row[j];
      if (!c->inP[q] && !c->ex[q] && c->pack_stamp[q] == st) {
        ok = 0;
        break;
      }
    }
    if (ok) {
      if (++pack > rem) return pack;
      for (int j = 0; j < 6; j++) {
        int q = row[j];
        if (!c->inP[q] && !c->ex[q]) c->pack_stamp[q] = st;
      }
    }
  }
  return pack;
}

static void push_split_task(Ctx *c) {
  if (c->ntrail < 0 || c->ntrail > MAX_TASK_TRAIL || c->nun < 0 || c->nun > MAX_TASK_UNSAT) {
    fprintf(stderr, "FATAL: split task bounds ntrail=%d nun=%d\n", c->ntrail, c->nun);
    fflush(stderr);
    _exit(4);
  }
  if (c->ntasks == c->captasks) {
    size_t nc = c->captasks ? c->captasks * 2 : 1024;
    SplitTask *nt = realloc(c->tasks, nc * sizeof(SplitTask));
    if (!nt) {
      fprintf(stderr, "FATAL: oom allocating split tasks\n");
      fflush(stderr);
      _exit(2);
    }
    c->tasks = nt;
    c->captasks = nc;
  }
  SplitTask *t = &c->tasks[c->ntasks++];
  t->col = c->min_col_forbidden;
  t->ntrail = c->ntrail;
  t->nun = c->nun;
  for (int i = 0; i < c->ntrail; i++) {
    t->trail_key[i] = c->q_keys[c->trail_q[i]];
    t->trail_k[i] = c->trail_k[i];
  }
  for (int i = 0; i < c->nun; i++) {
    t->unsat_key[i] = c->c_keys[c->unsatList[i]];
  }
}

static void dfs(Ctx *c) {
  if (c->split_depth > 0 && c->np >= c->split_depth && c->ntrail <= MAX_TASK_TRAIL && c->nun <= MAX_TASK_UNSAT) {
    push_split_task(c);
    return;
  }
  c->nodes++;
  if (c->nun == 0) {
    c->found_count++;
    if (c->n_saved < MAX_SAVED_WITS) {
      SavedWit *sw = &c->saved[c->n_saved++];
      sw->wt = c->np;
      for (int i = 0; i < c->np; i++) sw->qubits[i] = c->q_keys[c->Pq[i]];
    }
    return;
  }
  int rem = c->wmax - c->np;
  if (rem <= 0 || c->nun > rem * 3 || packing_lb(c, rem) > rem) return;
  int bc = -1, bcnt = INT_MAX;
  for (int i = 0; i < c->nun; i++) {
    int ch = c->unsatList[i], av = c->avail[ch];
    if (av < bcnt) {
      bcnt = av;
      bc = ch;
      if (av <= 1) break;
    }
  }
  if (bcnt == 0) return;
  int cands[6], nc = 0;
  for (int j = 0; j < 6; j++) {
    int q = c->cq[bc][j];
    if (!c->inP[q] && !c->ex[q]) cands[nc++] = q;
  }
  int outer_mark = c->ntrail;
  for (int j = 0; j < nc; j++) {
    int q = cands[j];
    if (c->ex[q]) continue;
    if (c->inP[q]) {
      dfs(c);
      break;
    }
    int mark = c->ntrail;
    c->chk_qh = c->chk_qt = 0;
    c->stab_qh = c->stab_qt = 0;
    if (assign_addq(c, q) && propagate(c)) dfs(c);
    undo_to(c, mark);
    c->chk_qh = c->chk_qt = 0;
    c->stab_qh = c->stab_qt = 0;
    if (!assign_ex(c, q) || !propagate(c)) break;
  }
  undo_to(c, outer_mark);
}

static void reset_ctx_sparse(Ctx *c) {
  for (int i = 0; i < c->nq; i++) {
    c->q_ht[c->q_ht_pos[i]] = 0;
    c->q_exp[i] = 0;
    c->inP[i] = 0;
    c->ex[i] = 0;
  }
  for (int i = 0; i < c->nc; i++) {
    c->c_ht[c->c_ht_pos[i]] = 0;
    c->syn[i] = 0;
  }
  for (int i = 0; i < c->ns; i++) {
    c->s_ht[c->s_ht_pos[i]] = 0;
    c->s_hit[i] = 0;
  }
  c->nq = c->nc = c->ns = 0;
  c->nun = c->np = c->ntrail = 0;
  c->nodes = 0;
  c->found_count = 0;
  c->n_saved = 0;
}

typedef struct {
  uint64_t nodes;
  int found, max_nq, max_nc, max_ns;
  int n_saved;
  SavedWit saved[MAX_SAVED_WITS];
} ColResult;

typedef struct {
  int side_is_Z;
  int w;
  SplitTask *tasks;
  size_t ntasks;
  uint8_t *task_completed;
  atomic_size_t next_task;
  atomic_int next_col;
  pthread_mutex_t res_mtx;
  int completed[14];
  ColResult res[14];
} SplitJob;

typedef struct {
  Ctx *ctx;
  SplitJob *job;
} WorkerArg;

static void *worker_col_fn(void *arg) {
  WorkerArg *wa = (WorkerArg *)arg;
  Ctx *c = wa->ctx;
  SplitJob *job = wa->job;
  c->side_is_Z = job->side_is_Z;
  c->wmax = job->w;
  c->split_depth = 0;
  for (;;) {
    int col = atomic_fetch_add(&job->next_col, 1);
    if (col < 0 || col >= 14) break;
    reset_ctx_sparse(c);
    c->min_col_forbidden = col;
    Key root = {0, 0, 0, 0, 0, 0, 0, (uint8_t)col, 0};
    int rid = intern_q(c, root);
    c->chk_qh = c->chk_qt = 0;
    c->stab_qh = c->stab_qt = 0;
    if (assign_addq(c, rid) && propagate(c)) dfs(c);
    ColResult *r = &job->res[col];
    r->nodes = c->nodes;
    r->found = c->found_count;
    r->max_nq = c->nq;
    r->max_nc = c->nc;
    r->max_ns = c->ns;
    r->n_saved = c->n_saved;
    for (int i = 0; i < c->n_saved; i++) r->saved[i] = c->saved[i];
    if (job->completed[col] != 0) {
      fprintf(stderr, "FATAL: duplicate root completion col=%d w=%d\n", col, job->w);
      fflush(stderr);
      _exit(4);
    }
    job->completed[col] = 1;
  }
  return NULL;
}

static void *worker_split_fn(void *arg) {
  WorkerArg *wa = (WorkerArg *)arg;
  Ctx *c = wa->ctx;
  SplitJob *job = wa->job;
  c->side_is_Z = job->side_is_Z;
  c->wmax = job->w;
  c->split_depth = 0;
  for (;;) {
    size_t idx = atomic_fetch_add(&job->next_task, 1);
    if (idx >= job->ntasks) break;
    const SplitTask *t = &job->tasks[idx];
    if (t->col < 0 || t->col >= 14 || t->ntrail < 0 || t->ntrail > MAX_TASK_TRAIL ||
        t->nun < 0 || t->nun > MAX_TASK_UNSAT) {
      fprintf(stderr, "FATAL: invalid split task idx=%zu col=%d ntrail=%d nun=%d\n",
              idx, t->col, t->ntrail, t->nun);
      fflush(stderr);
      _exit(4);
    }
    reset_ctx_sparse(c);
    c->min_col_forbidden = t->col;
    for (int i = 0; i < t->ntrail; i++) {
      int q = intern_q(c, t->trail_key[i]);
      if (t->trail_k[i] == 1) raw_addq(c, q);
      else raw_ex_set(c, q);
    }
    if (c->nun != t->nun) {
      fprintf(stderr, "FATAL: internal error: nun mismatch on split replay\n");
      fflush(stderr);
      _exit(4);
    }
    for (int i = 0; i < t->nun; i++) {
      int ch = intern_c(c, t->unsat_key[i]);
      c->unsatList[i] = ch;
      c->unsatPos[ch] = (uint8_t)i;
    }
    dfs(c);
    int lrc = pthread_mutex_lock(&job->res_mtx);
    if (lrc != 0) {
      fprintf(stderr, "FATAL: pthread_mutex_lock failed (rc=%d)\n", lrc);
      fflush(stderr);
      _exit(1);
    }
    ColResult *r = &job->res[t->col];
    r->nodes += c->nodes;
    r->found += c->found_count;
    if (c->nq > r->max_nq) r->max_nq = c->nq;
    if (c->nc > r->max_nc) r->max_nc = c->nc;
    if (c->ns > r->max_ns) r->max_ns = c->ns;
    for (int i = 0; i < c->n_saved && r->n_saved < MAX_SAVED_WITS; i++) {
      r->saved[r->n_saved++] = c->saved[i];
    }
    int urc = pthread_mutex_unlock(&job->res_mtx);
    if (urc != 0) {
      fprintf(stderr, "FATAL: pthread_mutex_unlock failed (rc=%d)\n", urc);
      fflush(stderr);
      _exit(1);
    }
    if (job->task_completed[idx] != 0) {
      fprintf(stderr, "FATAL: duplicate split task completion idx=%zu w=%d\n", idx, job->w);
      fflush(stderr);
      _exit(4);
    }
    job->task_completed[idx] = 1;
  }
  return NULL;
}

int main(int argc, char **argv) {
  int side = 1;
  if (argc > 1) {
    if (strcmp(argv[1], "Z") == 0) side = 1;
    else if (strcmp(argv[1], "X") == 0) side = 0;
    else {
      fprintf(stderr, "FATAL: side must be Z or X, got %s\n", argv[1]);
      return 2;
    }
  }
  int minw = (argc > 2) ? atoi(argv[2]) : 1;
  int maxw = (argc > 3) ? atoi(argv[3]) : 23;
  int threads = (argc > 4) ? atoi(argv[4]) : 4;
  int split_depth = (argc > 5) ? atoi(argv[5]) : 4;
  if (threads < 1) threads = 1;
  if (threads > 32) threads = 32;
  if (split_depth < 0) split_depth = 0;
  if (split_depth > 8) split_depth = 8;
  if (minw < 1 || maxw < minw) {
    fprintf(stderr, "FATAL: invalid weight interval minw=%d maxw=%d\n", minw, maxw);
    return 2;
  }
  if (maxw >= MAXWT) {
    fprintf(stderr, "FATAL: maxw exceeds MAXWT-1\n");
    return 2;
  }

  init_tables();

  Ctx *root_ctx = calloc(1, sizeof(Ctx));
  Ctx **ctxs = calloc((size_t)threads, sizeof(Ctx *));
  pthread_t *tids = calloc((size_t)threads, sizeof(pthread_t));
  WorkerArg *wargs = calloc((size_t)threads, sizeof(WorkerArg));
  if (!root_ctx || !ctxs || !tids || !wargs) {
    fprintf(stderr, "FATAL: oom\n");
    return 2;
  }
  for (int t = 0; t < threads; t++) {
    ctxs[t] = calloc(1, sizeof(Ctx));
    if (!ctxs[t]) {
      fprintf(stderr, "FATAL: oom allocating Ctx %d\n", t);
      return 2;
    }
  }

  for (int w = minw; w <= maxw; w++) {
    struct timespec t0, t1;
    clock_gettime(CLOCK_MONOTONIC, &t0);

    SplitJob job;
    memset(&job, 0, sizeof(job));
    job.side_is_Z = side;
    job.w = w;
    int mrc = pthread_mutex_init(&job.res_mtx, NULL);
    if (mrc != 0) {
      fprintf(stderr, "FATAL: pthread_mutex_init failed (rc=%d)\n", mrc);
      fflush(stderr);
      _exit(1);
    }

    int use_split = (threads > 1 && split_depth > 1 && w > split_depth + 1) ? split_depth : 0;
    root_ctx->ntasks = 0;

    if (use_split == 0) {
      atomic_init(&job.next_col, 0);
      int nt = threads;
      if (nt > 14) nt = 14;
      if (nt == 1) {
        wargs[0].ctx = ctxs[0];
        wargs[0].job = &job;
        worker_col_fn(&wargs[0]);
      } else {
        for (int t = 0; t < nt; t++) {
          wargs[t].ctx = ctxs[t];
          wargs[t].job = &job;
          int rc = pthread_create(&tids[t], NULL, worker_col_fn, &wargs[t]);
          if (rc != 0) {
            fprintf(stderr, "FATAL: pthread_create failed for worker %d at side=%c w=%d (rc=%d)\n",
                    t, side ? 'Z' : 'X', w, rc);
            fflush(stderr);
            _exit(1);
          }
        }
        for (int t = 0; t < nt; t++) {
          int rc = pthread_join(tids[t], NULL);
          if (rc != 0) {
            fprintf(stderr, "FATAL: pthread_join failed for worker %d at side=%c w=%d (rc=%d)\n",
                    t, side ? 'Z' : 'X', w, rc);
            fflush(stderr);
            _exit(1);
          }
        }
      }
    } else {
      root_ctx->side_is_Z = side;
      root_ctx->wmax = w;
      root_ctx->split_depth = use_split;
      for (int col = 0; col < 14; col++) {
        reset_ctx_sparse(root_ctx);
        root_ctx->min_col_forbidden = col;
        Key root = {0, 0, 0, 0, 0, 0, 0, (uint8_t)col, 0};
        int rid = intern_q(root_ctx, root);
        root_ctx->chk_qh = root_ctx->chk_qt = 0;
        root_ctx->stab_qh = root_ctx->stab_qt = 0;
        if (assign_addq(root_ctx, rid) && propagate(root_ctx)) dfs(root_ctx);
        ColResult *r = &job.res[col];
        r->nodes += root_ctx->nodes;
        r->found += root_ctx->found_count;
        if (root_ctx->nq > r->max_nq) r->max_nq = root_ctx->nq;
        if (root_ctx->nc > r->max_nc) r->max_nc = root_ctx->nc;
        if (root_ctx->ns > r->max_ns) r->max_ns = root_ctx->ns;
        for (int i = 0; i < root_ctx->n_saved && r->n_saved < MAX_SAVED_WITS; i++) {
          r->saved[r->n_saved++] = root_ctx->saved[i];
        }
        job.completed[col] = 1;
      }
      if (root_ctx->ntasks > 0) {
        job.tasks = root_ctx->tasks;
        job.ntasks = root_ctx->ntasks;
        job.task_completed = calloc(job.ntasks, sizeof(uint8_t));
        if (!job.task_completed) {
          fprintf(stderr, "FATAL: oom allocating task_completed\n");
          fflush(stderr);
          _exit(2);
        }
        atomic_init(&job.next_task, 0);
        int nt = threads;
        if ((size_t)nt > job.ntasks) nt = (int)job.ntasks;
        for (int t = 0; t < nt; t++) {
          wargs[t].ctx = ctxs[t];
          wargs[t].job = &job;
          int rc = pthread_create(&tids[t], NULL, worker_split_fn, &wargs[t]);
          if (rc != 0) {
            fprintf(stderr, "FATAL: pthread_create failed for split worker %d at side=%c w=%d (rc=%d)\n",
                    t, side ? 'Z' : 'X', w, rc);
            fflush(stderr);
            _exit(1);
          }
        }
        for (int t = 0; t < nt; t++) {
          int rc = pthread_join(tids[t], NULL);
          if (rc != 0) {
            fprintf(stderr, "FATAL: pthread_join failed for split worker %d at side=%c w=%d (rc=%d)\n",
                    t, side ? 'Z' : 'X', w, rc);
            fflush(stderr);
            _exit(1);
          }
        }
        size_t completed_tasks = 0;
        for (size_t i = 0; i < job.ntasks; i++) {
          if (job.task_completed[i] == 1) completed_tasks++;
        }
        free(job.task_completed);
        job.task_completed = NULL;
        if (completed_tasks != job.ntasks) {
          fprintf(stderr, "FATAL: incomplete split task coverage at side=%c w=%d: %zu/%zu\n",
                  side ? 'Z' : 'X', w, completed_tasks, job.ntasks);
          fflush(stderr);
          _exit(1);
        }
      }
    }
    int drc = pthread_mutex_destroy(&job.res_mtx);
    if (drc != 0) {
      fprintf(stderr, "FATAL: pthread_mutex_destroy failed (rc=%d)\n", drc);
      fflush(stderr);
      _exit(1);
    }

    int completed_roots = 0;
    for (int col = 0; col < 14; col++) {
      if (job.completed[col] == 1) completed_roots++;
    }
    if (completed_roots != 14) {
      fprintf(stderr, "FATAL: incomplete root coverage at side=%c w=%d: completed_roots=%d/14\n",
              side ? 'Z' : 'X', w, completed_roots);
      fflush(stderr);
      _exit(1);
    }

    uint64_t total_nodes = 0;
    int total_found = 0, max_nq = 0, max_nc = 0, max_ns = 0;
    for (int col = 0; col < 14; col++) {
      total_nodes += job.res[col].nodes;
      total_found += job.res[col].found;
      if (job.res[col].max_nq > max_nq) max_nq = job.res[col].max_nq;
      if (job.res[col].max_nc > max_nc) max_nc = job.res[col].max_nc;
      if (job.res[col].max_ns > max_ns) max_ns = job.res[col].max_ns;
    }
    clock_gettime(CLOCK_MONOTONIC, &t1);
    double sec = (t1.tv_sec - t0.tv_sec) + 1e-9 * (t1.tv_nsec - t0.tv_nsec);
    printf("LEVEL side=%c w=%d nodes=%llu found=%d max_nq=%d max_nc=%d max_ns=%d tasks=%zu completed_roots=%d/14 sec=%.2f\n",
           side ? 'Z' : 'X', w, (unsigned long long)total_nodes, total_found,
           max_nq, max_nc, max_ns, root_ctx->ntasks, completed_roots, sec);
    for (int col = 0; col < 14; col++) {
      for (int wi = 0; wi < job.res[col].n_saved; wi++) {
        const SavedWit *sw = &job.res[col].saved[wi];
        printf("WITNESS side=%c w=%d col=%d idx=%d wt=%d qubits=[",
               side ? 'Z' : 'X', w, col, wi, sw->wt);
        for (int i = 0; i < sw->wt; i++) {
          Key k = sw->qubits[i];
          if (i) printf(",");
          printf("[%u,%d,%d,%d,%d,%d,%d,%d,%u]",
                 (unsigned)k.idx, (int)k.v0, (int)k.v1, (int)k.v2, (int)k.v3,
                 (int)k.a3, (int)k.a4, (int)k.a5, (unsigned)k.t2);
        }
        printf("]\n");
      }
    }
    fflush(stdout);
  }

  free(root_ctx->tasks);
  free(root_ctx);
  for (int t = 0; t < threads; t++) free(ctxs[t]);
  free(ctxs);
  free(tids);
  free(wargs);
  return 0;
}
