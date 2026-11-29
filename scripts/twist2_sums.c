/* Twisted modular-symbol sums for quadratic twists of a prime-level elliptic curve E0.
 *
 * For a fundamental discriminant d with gcd(d,N)=1 and m=|d| the integer
 *     S(d) = sum_{a mod m} chi_d(a) * {a/m, oo}^(sign)      (scaled by the table denominator D)
 * is computed exactly in 64-bit integer arithmetic, using the continued fraction expansion of a/m
 * and the table of values of the modular symbol on Manin symbols (c:d) in P^1(Z/N)
 * (tables written by twist2_tables.gp; the plus symbol is used for d>0, the minus symbol for d<0).
 * L(E0^(d),1) = 0 exactly iff S(d) = 0.
 *
 * usage: twist2_sums N DMAX SHARD NSHARDS OUTFILE
 * Fundamental discriminants d, 1<|d|<DMAX, N not dividing d, are numbered in increasing order of
 * (|d|, sign); this process handles those with index = SHARD mod NSHARDS.  Output lines: "[d,S]".
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
static ll N, D[2];
static ll *T[2];          /* T[0]: plus table, T[1]: minus table */
static int *inv;

static int jacobi(ll n, ll m) {       /* m odd positive */
    int r = 1; n %= m; if (n < 0) n += m;
    while (n) {
        while ((n & 1) == 0) { n >>= 1; if ((m & 7) == 3 || (m & 7) == 5) r = -r; }
        ll t = n; n = m; m = t;
        if ((n & 3) == 3 && (m & 3) == 3) r = -r;
        n %= m;
    }
    return m == 1 ? r : 0;
}
static int kron(ll d, ll a) {         /* (d|a), a>0 */
    int r = 1;
    if (d % 2 == 0 && a % 2 == 0) return 0;
    while ((a & 1) == 0) { a >>= 1; ll dm = ((d % 8) + 8) % 8; if (dm == 3 || dm == 5) r = -r; }
    return r * jacobi(d, a);
}
static inline int idx(ll c, ll d) {   /* (c:d) in P^1(Z/N), N prime; c,d any integers */
    ll cm = ((c % N) + N) % N;
    if (cm == 0) return 0;
    ll dm = ((d % N) + N) % N;
    return 1 + (int)((dm * inv[cm]) % N);
}
static void loadtab(const char *fn, int s) {
    FILE *f = fopen(fn, "r"); if (!f) { perror(fn); exit(1); }
    ll n; if (fscanf(f, "%lld %lld", &n, &D[s]) != 2 || n != N) { fprintf(stderr, "bad table %s\n", fn); exit(1); }
    T[s] = malloc((N + 1) * sizeof(ll));
    for (ll i = 0; i <= N; i++) if (fscanf(f, "%lld", &T[s][i]) != 1) { fprintf(stderr, "short table\n"); exit(1); }
    fclose(f);
}
static ll twistsum(ll d) {
    int s = d > 0 ? 0 : 1; ll m = d > 0 ? d : -d; ll *t = T[s]; ll S = 0;
    for (ll a = 1; a < m; a++) {
        int chi = kron(d, a); if (!chi) continue;
        /* convergents of a/m = [0; a1, a2, ...] */
        ll qm1 = 0, q0 = 1;              /* q_{-1}, q_0 */
        ll val = t[0];                   /* k=0 term: (0:1) */
        ll x = m, y = a; int k = 0;
        while (y) {
            ll aq = x / y, r = x % y; x = y; y = r; k++;   /* k-th partial quotient, k>=1 */
            ll q1 = aq * q0 + qm1;                          /* q_k */
            ll c = (k & 1) ? -q0 : q0;                      /* (-1)^k * q_{k-1} */
            val += t[idx(c, q1)];
            qm1 = q0; q0 = q1;
        }
        S += chi * val;
    }
    return S;
}
int main(int argc, char **argv) {
    if (argc < 6) return 1;
    N = atoll(argv[1]); ll DMAX = atoll(argv[2]); int shard = atoi(argv[3]), ns = atoi(argv[4]);
    char fn[256];
    snprintf(fn, sizeof fn, "bsd-research/data/twist2/table_%lld_p.txt", N); loadtab(fn, 0);
    snprintf(fn, sizeof fn, "bsd-research/data/twist2/table_%lld_m.txt", N); loadtab(fn, 1);
    inv = malloc((N + 1) * sizeof(int)); inv[0] = 0;
    for (ll c = 1; c < N; c++) { ll r = 1, b = c, e = N - 2; while (e) { if (e & 1) r = r * b % N; b = b * b % N; e >>= 1; } inv[c] = (int)r; }
    char *sqf = malloc(DMAX + 1); memset(sqf, 1, DMAX + 1);
    for (ll p = 2; p * p <= DMAX; p++) for (ll j = p * p; j <= DMAX; j += p * p) sqf[j] = 0;
    char tmp[300]; snprintf(tmp, sizeof tmp, "%s.tmp", argv[5]);
    FILE *out = fopen(tmp, "w"); if (!out) { perror(tmp); return 1; }
    ll cnt = 0;
    for (ll m = 2; m < DMAX; m++) for (int sg = 1; sg >= -1; sg -= 2) {
        ll d = sg * m, ok = 0;
        if (((d % 4) + 4) % 4 == 1) ok = sqf[m];
        else if (m % 4 == 0 && sqf[m / 4]) { ll mm = sg * (m / 4); ll r = ((mm % 4) + 4) % 4; ok = (r == 2 || r == 3); }
        if (!ok || d % N == 0) continue;
        if (cnt++ % ns != shard) continue;
        fprintf(out, "[%lld,%lld]\n", d, twistsum(d));
    }
    fclose(out); rename(tmp, argv[5]);
    return 0;
}
