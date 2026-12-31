import java.io.*; import java.nio.*; import java.nio.file.*; import java.util.*;
/** FINDMAP: least average number of entries of g's table to read, over all adaptive ways (exact), until (V) one view is surely a best view of g, (G) g itself is known.
 *  A state = each of the N entries read as 0, read as 1, or open (digit 2); its children have smaller numbers. java Reads.java N FILE */
public class Reads {
  static int N, S, F, words; static long[][] D; static int[] table; static int[] pow;
  public static void main(String[] a) throws Exception {
    int n = Integer.parseInt(a[0]); N = 1 << n; F = 1 << N; pow = new int[N + 1]; pow[0] = 1; for (int i = 0; i < N; i++) pow[i + 1] = 3 * pow[i]; S = pow[N];
    LongBuffer b = ByteBuffer.wrap(Files.readAllBytes(Path.of(a[1]))).asLongBuffer(); words = b.capacity() / F - 1; D = new long[words + 1][F]; for (int f = 0; f < F; f++) for (int w = 0; w <= words; w++) D[w][f] = b.get();
    table = new int[F]; for (int f = 0; f < F; f++) { int s = 0; for (int i = 0; i < N; i++) if ((f >> i & 1) == 1) s += pow[i]; table[f] = s; }
    open = new byte[S]; for (int s = 1; s < S; s++) { int t = s, i = 0; open[s] = -1; while (t > 0) { if (t % 3 == 2) { open[s] = (byte) i; break; } t /= 3; i++; } } open[0] = -1;
    int K = 0; for (int f = 0; f < F; f++) K = Math.max(K, (int) D[0][f] + 1);
    System.out.println("told | size | yes | V: average, most | G: average, most");
    boolean[] in = new boolean[F]; for (int f = 1; f < F - 1; f++) in[f] = true; run("nothing", in);
    for (int m = 1; m <= N / 2; m++) { in = new boolean[F]; for (int f = 0; f < F; f++) in[f] = Integer.bitCount(f) == m; run("count " + m, in); }
    for (int k = 0; k < K; k++) { in = new boolean[F]; int y = 0; for (int f = 0; f < F; f++) if (D[0][f] == k) { in[f] = true; y = Integer.bitCount(f); } if (y > 0 && y <= N / 2) run("twin " + k, in); }
  }
  static byte[] open;
  static void run(String name, boolean[] in) {
    int[] W = new int[S]; for (int f = 0; f < F; f++) if (in[f]) W[table[f]] = 1;
    for (int s = 0; s < S; s++) { int o = open[s]; if (o >= 0) W[s] = W[s - 2 * pow[o]] + W[s - pow[o]]; }
    BitSet done = new BitSet(S); long[] A = new long[S];
    for (int w = 1; w <= words; w++) {
      Arrays.fill(A, -1L); for (int f = 0; f < F; f++) if (in[f]) A[table[f]] = D[w][f];
      for (int s = 0; s < S; s++) { int o = open[s]; if (o >= 0) A[s] = A[s - 2 * pow[o]] & A[s - pow[o]]; if (A[s] != 0) done.set(s); }
    }
    A = null; int y = -1; for (int f = 0; f < F; f++) if (in[f]) { int c = Integer.bitCount(f); y = y < 0 || y == c ? c : 99; }
    double[] v = solve(W, done), g = solve(W, null);
    System.out.printf(Locale.US, "%s | %d | %d | %.4f %d | %.4f %d%n", name, W[S - 1], y, v[0], (int) v[1], g[0], (int) g[1]);
  }
  static double[] solve(int[] W, BitSet done) { // least total reads over all candidates; and, separately, the least worst case
    int[] C = new int[S]; byte[] M = new byte[S];
    for (int s = 0; s < S; s++) {
      if (W[s] <= 1 || (done != null && done.get(s))) continue; int best = Integer.MAX_VALUE, m = 99, t = s;
      for (int i = 0; t > 0; i++, t /= 3) if (t % 3 == 2) { int p = s - 2 * pow[i], q = s - pow[i]; best = Math.min(best, C[p] + C[q]); m = Math.min(m, Math.max(M[p], M[q])); }
      C[s] = best + W[s]; M[s] = (byte) (m + 1);
    }
    return new double[]{(double) C[S - 1] / W[S - 1], M[S - 1]};
  }
}
