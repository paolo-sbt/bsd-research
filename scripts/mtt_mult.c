/* mtt_mult.c - Riemann sums of the Mazur-Tate-Teitelbaum measure at a multiplicative prime.

   Input (stdin, whitespace separated):
     N  p  n  imax  ap
     k  l_1 e_1 ... l_k e_k          (factorisation of N)
     S  t_0 ... t_{S-1}              (S = #P^1(Z/N); t_idx = phi on the Manin symbol idx)
   phi(path) is an integer-valued Gamma_0(N)-invariant function on Div^0(P^1(Q)) (the scaled plus
   modular symbol of E).  t_idx = phi({g(0), g(oo)}) for any g in SL_2(Z) whose bottom row is the
   P^1(Z/N) element idx (index convention: see p1_index and scripts/padic_mult.py).

   phi({oo, r/q}) is evaluated by the Manin continued-fraction trick: with convergents
   p_k/q_k of r/q (p_{-1}/q_{-1} = 1/0), {oo, r/q} = sum_k {p_{k-1}/q_{k-1}, p_k/q_k} and
   {p_{k-1}/q_{k-1}, p_k/q_k} = h{0, oo} with h = [p_k, s p_{k-1}; q_k, s q_{k-1}],
   s = (-1)^(k-1), det h = 1; bottom row (q_k : s q_{k-1}).

   Output (stdout, one line):
     n  dist_ok  c0_ok  phi0  c_0 ... c_imax        (c_i in [0, p^n), mod p^n)
   with  Q = p^n, u = 1 + p, w(a) = a^(p^(n-1)) mod Q (Teichmueller mod p^n),
     c_i = sum_{a=1}^{p-1} sum_{j=0}^{p^(n-1)-1} ap^n phi({oo, w(a) u^j / Q}) binom(j, i)  mod Q.
   dist_ok: exact check sum_{t<p} phi({oo,(r + t p^(n-1))/Q}) = ap phi({oo, r/p^(n-1)}) for every
            r prime to p, 0 < r < p^(n-1)  (U_p-eigen property; n >= 2).
   c0_ok:   exact check sum over all units x mod Q of ap^n phi({oo,x/Q}) = (1 - ap) phi({oo,0}).
*/
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

typedef __int128 i128;
static int64_t N, nf, L[16], E[16], P[16], SZ[16], STR[16];
static int64_t *INV[16];
static int64_t *T;
static int64_t S;

static int64_t md(int64_t a, int64_t m) { a %= m; return a < 0 ? a + m : a; }

static int64_t p1_index(int64_t c, int64_t d) {
  int64_t idx = 0;
  for (int i = 0; i < nf; i++) {
    int64_t Pi = P[i], l = L[i];
    int64_t cc = md(c, Pi), dd = md(d, Pi), ix;
    if (dd % l) ix = cc * INV[i][dd] % Pi;
    else {
      if (cc % l == 0) { fprintf(stderr, "not in P1\n"); exit(3); }
      int64_t t = dd * INV[i][cc] % Pi;   /* divisible by l */
      ix = Pi + t / l;
    }
    idx += ix * STR[i];
  }
  return idx;
}

/* phi({oo, r/q}), 0 <= r < q, gcd(r,q) = 1 (r = 0 only for q = 1) */
static int64_t phi(int64_t r, int64_t q) {
  int64_t pm1 = 1, qm1 = 0, pk, qk, a, x = r, y = q, s = -1; /* s = (-1)^(k-1), k = 0 */
  int64_t pm2 = 0, qm2 = 1, tot = 0;
  /* k = 0: a_0 = floor(r/q) */
  while (1) {
    a = x / y;
    pk = a * pm1 + pm2; qk = a * qm1 + qm2;
    tot += T[p1_index(qk, s * qm1)];
    int64_t rem = x - a * y;
    if (rem == 0) break;
    x = y; y = rem;
    pm2 = pm1; qm2 = qm1; pm1 = pk; qm1 = qk; s = -s;
  }
  (void)pk;
  return tot;
}

static int64_t powmod(int64_t b, int64_t e, int64_t m) {
  i128 r = 1, x = md(b, m);
  while (e) { if (e & 1) r = r * x % m; x = x * x % m; e >>= 1; }
  return (int64_t)r;
}

int main(void) {
  int64_t p, n, imax, ap;
  if (scanf("%lld %lld %lld %lld %lld", (long long *)&N, (long long *)&p, (long long *)&n,
            (long long *)&imax, (long long *)&ap) != 5) return 2;
  if (scanf("%lld", (long long *)&nf) != 1) return 2;
  int64_t stride = 1;
  for (int i = 0; i < nf; i++) {
    if (scanf("%lld %lld", (long long *)&L[i], (long long *)&E[i]) != 2) return 2;
    P[i] = 1; for (int k = 0; k < E[i]; k++) P[i] *= L[i];
    SZ[i] = P[i] + P[i] / L[i];
    STR[i] = stride; stride *= SZ[i];
    INV[i] = calloc(P[i], sizeof(int64_t));
    for (int64_t a = 1; a < P[i]; a++) if (a % L[i]) {
      /* inverse by extended Euclid */
      int64_t r0 = P[i], r1 = a, t0 = 0, t1 = 1;
      while (r1) { int64_t qq = r0 / r1, tmp = r0 - qq * r1; r0 = r1; r1 = tmp;
                   tmp = t0 - qq * t1; t0 = t1; t1 = tmp; }
      INV[i][a] = md(t0, P[i]);
    }
  }
  if (scanf("%lld", (long long *)&S) != 1 || S != stride) { fprintf(stderr, "bad S\n"); return 2; }
  T = malloc(S * sizeof(int64_t));
  for (int64_t i = 0; i < S; i++) if (scanf("%lld", (long long *)&T[i]) != 1) return 2;

  int64_t Q = 1; for (int k = 0; k < n; k++) Q *= p;
  int64_t q1 = Q / p, u = 1 + p;
  int64_t sgn = (ap == -1 && (n & 1)) ? -1 : 1;   /* ap^n */
  int64_t phi0 = phi(0, 1);
  /* distribution check (exact) */
  int dist_ok = 1;
  for (int64_t r = 1; r < q1; r++) {
    if (r % p == 0) continue;
    i128 s = 0;
    for (int64_t t = 0; t < p; t++) s += phi(r + t * q1, Q);
    if (s != (i128)ap * phi(r, q1)) { dist_ok = 0; break; }
  }
  if (n >= 2 && q1 == 1) dist_ok = 0;
  /* Riemann sums */
  i128 *c = calloc(imax + 1, sizeof(i128));
  i128 total = 0;
  for (int64_t a = 1; a < p; a++) {
    int64_t w = powmod(a, q1, Q), x = w;
    for (int64_t j = 0; j < q1; j++) {
      int64_t m = sgn * phi(x, Q);
      total += m;
      int64_t mm = md(m, Q);
      /* binom(j, i) mod Q, exact in 128 bits for i <= 4, j < 2^31 */
      i128 b = 1;
      c[0] = (c[0] + mm) % Q;
      for (int64_t i = 1; i <= imax; i++) {
        b = b * (j - i + 1) / i;            /* exact: binom(j,i) = binom(j,i-1)(j-i+1)/i */
        if (b == 0) break;
        c[i] = (c[i] + (i128)mm * (int64_t)(b % Q)) % Q;
      }
      x = (int64_t)((i128)x * u % Q);
    }
  }
  int c0_ok = (total == (i128)(1 - ap) * phi0);
  printf("%lld %d %d %lld", (long long)n, dist_ok, c0_ok, (long long)phi0);
  for (int64_t i = 0; i <= imax; i++) printf(" %lld", (long long)md((int64_t)c[i], Q));
  printf("\n");
  return 0;
}
