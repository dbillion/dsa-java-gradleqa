package dsa;

import java.util.*;
import java.util.function.*;
import java.util.stream.*;

/**
 * Modern-Java rewrites, kept SEPARATE from Algorithms.java.
 * Nothing here replaces the tested originals — these are the "modern rewrite"
 * code blocks shown in the README, verified equivalent by RewriteVerify.
 */
public final class Rewrites {

    /** Q1: Kadane via a record carrier + reduce-style fold over indices. */
    public static Algorithms.SubarrayResult maxSumSubarray(int[] nums) {
        record Run(int bestSum, int bestStart, int bestEnd, int curSum, int curStart) {}
        var r = new Run(nums[0], 0, 0, nums[0], 0);
        for (int i = 1; i < nums.length; i++) {
            var next = r.curSum() < 0 ? new Run(r.bestSum(), r.bestStart(), r.bestEnd(), nums[i], i)
                                      : new Run(r.bestSum(), r.bestStart(), r.bestEnd(), r.curSum() + nums[i], r.curStart());
            r = next.curSum() > next.bestSum()
                    ? new Run(next.curSum(), next.curStart(), i, next.curSum(), next.curStart())
                    : next;
        }
        return new Algorithms.SubarrayResult(r.bestSum(), Arrays.copyOfRange(nums, r.bestStart(), r.bestEnd() + 1));
    }

    /** Q3: two sum — same map, but Optional-free early exit stays clearest. */
    public static int[] twoSum(int[] nums, int target) {
        var seen = new HashMap<Integer, Integer>();
        return IntStream.range(0, nums.length)
                .filter(i -> {
                    if (seen.containsKey(target - nums[i])) return true;
                    seen.put(nums[i], i);
                    return false;
                })
                .mapToObj(i -> new int[]{seen.get(target - nums[i]), i})
                .findFirst()
                .orElseThrow(() -> new NoSuchElementException("no two sum solution"));
    }

    /** Q5: missing number as an XOR reduction. */
    public static int missingNumber(int[] nums) {
        return IntStream.range(0, nums.length)
                .map(i -> i ^ nums[i])
                .reduce(nums.length, (a, b) -> a ^ b);
    }

    /** Q12: longest common prefix via reduce over the array. */
    public static String longestCommonPrefix(String[] strs) {
        return Arrays.stream(strs).reduce((p, s) -> {
            var acc = p;
            while (!s.startsWith(acc)) acc = acc.substring(0, acc.length() - 1);
            return acc;
        }).orElse("");
    }

    /** Q32: climb stairs via an iterated rolling record. */
    public static int climbStairs(int n) {
        record Pair(int a, int b) {}
        return n < 3 ? n
                : Stream.iterate(new Pair(1, 2), p -> new Pair(p.b(), p.a() + p.b()))
                        .limit(n - 1)
                        .reduce((x, y) -> y)
                        .orElseThrow()
                        .b();
    }

    /** A8: sieve — boolean array stays, collection becomes a stream. */
    public static List<Integer> sieve(int n) {
        var prime = new boolean[n + 1];
        Arrays.fill(prime, true);
        for (int p = 2; p * p <= n; p++)
            if (prime[p]) for (int i = p * p; i <= n; i += p) prime[i] = false;
        return IntStream.rangeClosed(2, Math.max(1, n))
                .filter(i -> i <= n && prime[i])
                .boxed()
                .toList();
    }

    /** A4: heap sort as a stream drain of the priority queue. */
    public static <T extends Comparable<? super T>> List<T> heapSort(List<T> input) {
        var heap = new PriorityQueue<T>(input);
        return Stream.generate(heap::poll).limit(input.size()).toList();
    }

    /**
     * Q6: merge two sorted arrays.
     * NOTE: this is a COMPLEXITY REGRESSION — O((n+m) log(n+m)) vs the
     * original's O(n+m) two-pointer merge. Included only to show the
     * declarative form; the original is the correct choice.
     */
    public static int[] mergeTwoSorted(int[] a, int[] b) {
        return IntStream.concat(Arrays.stream(a), Arrays.stream(b)).sorted().toArray();
    }

    /** Q13: valid parentheses — pattern-matching switch over the bracket kinds. */
    public static boolean isValidParentheses(String s) {
        var stack = new ArrayDeque<Character>();
        for (char c : s.toCharArray()) {
            switch (c) {
                case '(', '[', '{' -> stack.push(c);
                case ')' -> { if (stack.isEmpty() || stack.pop() != '(') return false; }
                case ']' -> { if (stack.isEmpty() || stack.pop() != '[') return false; }
                case '}' -> { if (stack.isEmpty() || stack.pop() != '{') return false; }
                default -> { }
            }
        }
        return stack.isEmpty();
    }

    /** Q8: first unique char — one stream for counts, one for the index. */
    public static OptionalInt firstUniqueChar(String s) {
        var counts = s.chars().boxed()
                .collect(Collectors.groupingBy(c -> c, LinkedHashMap::new, Collectors.counting()));
        return IntStream.range(0, s.length())
                .filter(i -> counts.get((int) s.charAt(i)) == 1L)
                .findFirst();
    }

    /** Q33: coin change — inner loop becomes a min over the coin stream. */
    public static int coinChange(int[] coins, int amount) {
        var dp = new int[amount + 1];
        Arrays.fill(dp, amount + 1);
        dp[0] = 0;
        for (int a = 1; a <= amount; a++) {
            final int cur = a;
            dp[cur] = Arrays.stream(coins)
                    .filter(c -> c <= cur)
                    .map(c -> dp[cur - c] + 1)
                    .min()
                    .orElse(amount + 1);
        }
        return dp[amount] > amount ? -1 : dp[amount];
    }

    /** A13: kruskal — sort with a comparator, fold the edges. */
    public static int kruskal(int n, int[][] edges) {
        var sorted = Arrays.stream(edges)
                .sorted(Comparator.comparingInt(e -> e[2]))
                .toList();
        var uf = new Algorithms.UnionFind(n);
        int total = 0, count = 0;
        for (var e : sorted) if (uf.union(e[0], e[1])) { total += e[2]; count++; }
        return count == n - 1 ? total : -1;
    }

    /** A33: connected components — count roots with a stream. */
    public static int connectedComponents(int n, int[][] edges) {
        var uf = new Algorithms.UnionFind(n);
        Arrays.stream(edges).forEach(e -> uf.union(e[0], e[1]));
        return (int) IntStream.range(0, n).filter(i -> uf.find(i) == i).count();
    }

    /** Q31: fib — rolling record, no memo array. */
    public static long fib(int n) {
        record P(long a, long b) {}
        return n < 2 ? n
                : Stream.iterate(new P(0, 1), p -> new P(p.b(), p.a() + p.b()))
                        .limit(n + 1)
                        .reduce((x, y) -> y)
                        .orElseThrow()
                        .a();
    }

    /** Q9: remove duplicates — in-place write pointer kept (streams cannot mutate in place). */
    public static int removeDuplicates(int[] nums) {
        if (nums.length == 0) return 0;
        int k = 1;
        for (int i = 1; i < nums.length; i++) if (nums[i] != nums[k - 1]) nums[k++] = nums[i];
        return k;
    }
}
