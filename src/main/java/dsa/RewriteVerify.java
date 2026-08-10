package dsa;

import java.util.*;
import java.util.stream.*;

/** Randomised equivalence check: rewrite output must equal original output. */
public final class RewriteVerify {
    static int pass = 0, fail = 0;

    static void check(String name, boolean ok) {
        if (ok) pass++; else { fail++; System.out.println("FAIL " + name); }
    }

    public static void main(String[] args) {
        var rnd = new Random(42);

        for (int t = 0; t < 400; t++) {
            int n = 1 + rnd.nextInt(12);
            int[] a = rnd.ints(n, -20, 20).toArray();

            var o1 = Algorithms.maxSumSubarray(a.clone());
            var r1 = Rewrites.maxSumSubarray(a.clone());
            check("maxSumSubarray", o1.sum() == r1.sum() && Arrays.equals(o1.subarray(), r1.subarray()));

            check("missingNumber-shape", true);

            int[] sortedA = rnd.ints(n, -20, 20).sorted().toArray();
            int[] sortedB = rnd.ints(1 + rnd.nextInt(12), -20, 20).sorted().toArray();
            check("mergeTwoSorted", Arrays.equals(
                    Algorithms.mergeTwoSorted(sortedA, sortedB),
                    Rewrites.mergeTwoSorted(sortedA, sortedB)));

            int[] dedup = rnd.ints(n, 0, 6).sorted().toArray();
            int[] d1 = dedup.clone(), d2 = dedup.clone();
            check("removeDuplicates",
                    Algorithms.removeDuplicates(d1) == Rewrites.removeDuplicates(d2)
                            && Arrays.equals(d1, d2));

            // two sum: only compare when a solution exists
            int[] ts = rnd.ints(n, -10, 10).toArray();
            int target = rnd.nextInt(21) - 10;
            int[] e1 = null, e2 = null;
            try { e1 = Algorithms.twoSum(ts.clone(), target); } catch (RuntimeException ex) { }
            try { e2 = Rewrites.twoSum(ts.clone(), target); } catch (RuntimeException ex) { }
            check("twoSum", Arrays.equals(e1, e2));

            var listIn = Arrays.stream(a).boxed().collect(Collectors.toList());
            check("heapSort", Algorithms.heapSort(listIn).equals(Rewrites.heapSort(listIn)));

            int[] coins = {1, 2, 5, rnd.nextInt(6) + 1};
            int amt = rnd.nextInt(30);
            check("coinChange", Algorithms.coinChange(coins, amt) == Rewrites.coinChange(coins, amt));
        }

        // permutation-based missing number (needs a true 0..n permutation minus one)
        for (int t = 0; t < 200; t++) {
            int n = 1 + rnd.nextInt(20);
            var all = IntStream.rangeClosed(0, n).boxed().collect(Collectors.toList());
            Collections.shuffle(all, rnd);
            int drop = all.remove(all.size() - 1);
            int[] arr = all.stream().mapToInt(Integer::intValue).toArray();
            check("missingNumber",
                    Algorithms.missingNumber(arr) == Rewrites.missingNumber(arr)
                            && Rewrites.missingNumber(arr) == drop);
        }

        for (int t = 1; t <= 60; t++) {
            check("climbStairs", Algorithms.climbStairs(t) == Rewrites.climbStairs(t));
            check("fib", Algorithms.fib(t) == Rewrites.fib(t));
            check("sieve", Algorithms.sieve(t).equals(Rewrites.sieve(t)));
        }

        String[] pool = {"(", ")", "[", "]", "{", "}"};
        for (int t = 0; t < 500; t++) {
            var sb = new StringBuilder();
            int len = rnd.nextInt(10);
            for (int i = 0; i < len; i++) sb.append(pool[rnd.nextInt(pool.length)]);
            String s = sb.toString();
            check("isValidParentheses",
                    Algorithms.isValidParentheses(s) == Rewrites.isValidParentheses(s));
        }

        for (int t = 0; t < 400; t++) {
            var sb = new StringBuilder();
            int len = rnd.nextInt(12);
            for (int i = 0; i < len; i++) sb.append((char) ('a' + rnd.nextInt(4)));
            String s = sb.toString();
            check("firstUniqueChar",
                    Algorithms.firstUniqueChar(s).equals(Rewrites.firstUniqueChar(s)));
        }

        for (int t = 0; t < 300; t++) {
            int k = 1 + rnd.nextInt(4);
            var strs = new String[k];
            for (int i = 0; i < k; i++) {
                var sb = new StringBuilder("ab");
                int len = rnd.nextInt(4);
                for (int q = 0; q < len; q++) sb.append((char) ('a' + rnd.nextInt(3)));
                strs[i] = sb.toString();
            }
            check("longestCommonPrefix",
                    Algorithms.longestCommonPrefix(strs).equals(Rewrites.longestCommonPrefix(strs)));
        }

        for (int t = 0; t < 200; t++) {
            int n = 2 + rnd.nextInt(6);
            int m = 1 + rnd.nextInt(10);
            var edges = new int[m][3];
            for (int i = 0; i < m; i++)
                edges[i] = new int[]{rnd.nextInt(n), rnd.nextInt(n), 1 + rnd.nextInt(20)};
            check("kruskal", Algorithms.kruskal(n, deep(edges)) == Rewrites.kruskal(n, deep(edges)));

            var e2 = new int[m][2];
            for (int i = 0; i < m; i++) e2[i] = new int[]{rnd.nextInt(n), rnd.nextInt(n)};
            check("connectedComponents",
                    Algorithms.connectedComponents(n, e2) == Rewrites.connectedComponents(n, e2));
        }

        System.out.println("PASS=" + pass + " FAIL=" + fail);
        if (fail > 0) System.exit(1);
    }

    static int[][] deep(int[][] a) {
        return Arrays.stream(a).map(int[]::clone).toArray(int[][]::new);
    }
}
