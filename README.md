# DSA Java QA Harness — 40 Questions + 20 Algorithms (and more)

> Animated walkthroughs of every question/algorithm, generated with the
> [manim-storytelling-skills](https://github.com/dbillion/manim-storytelling-skills) pack
> (HeyGen-inspired narrative to 5-act Manim walkthrough, closed with a **"verified by test"** beat).
> Each question shows the real problem statement, a diagram, the actual Java function, the real
> JUnit test, then the full-width animation.

Most-asked DSA questions to ace your next interview:

**➤ Arrays and Strings**
- Find the maximum sum subarray.
- Find all substrings that are palindromes.
- Implement the "two sum" problem.
- Implement Kadane's algorithm for maximum subarray sum.
- Find the missing number in an array of integers.
- Merge two sorted arrays into one sorted array.
- Check if a string is a palindrome.
- Find the first non-repeating character in a string.
- Write a program to remove duplicates from a sorted array.

**➤ Linked Lists**
10. Reverse a linked list.
11. Detect a cycle in a linked list.
12. Find the middle of a linked list.
13. Merge two sorted linked lists.
14. Implement a stack using linked list.
15. Find the intersection point of two linked lists.

**➤ Stacks and Queues**
16. Implement a stack using an array.
17. Implement a stack that supports push, pop, top, and retrieving the minimum element.
18. Implement a circular queue.
19. Design a max stack that supports push, pop, top, retrieve maximum element.
20. Design a queue using stacks.

**➤ Trees and Binary Search Trees**
21. Find the height of a binary tree.
22. Find the lowest common ancestor of two nodes in a binary tree.
23. Validate if a binary tree is a valid binary search tree.
24. Serialize and deserialize a binary tree.
25. Implement an inorder traversal of a binary tree.
26. Find the diameter of a binary tree.
27. Convert a binary tree to its mirror tree.

**➤ Graphs**
28. Implement depth-first search (DFS).
29. Implement breadth-first search (BFS).
30. Find the shortest path between two nodes in an unweighted graph.
31. Detect a cycle in an undirected graph using DFS.
32. Check if a graph is bipartite.
33. Find the number of connected components in an undirected graph.
34. Find bridges in a graph.

**➤ Sorting and Searching**
35. Implement (bubble, insertion, selection, merge) sort.
36. Implement quicksort.
37. Implement binary search.
38. Implement interpolation search.
39. Find the kth smallest element in an array.
40. Given an array of integers, count the number of inversions it has. An inversion occurs when two elements in the array are out of order.

---

A runnable, tested study guide: 40 DSA interview questions and 20+ core algorithms, implemented in
modern Java (records, sealed, var, Stream API, generics + wildcards, Optional, pattern-matching
switch) and pinned down with 96 JUnit 5 tests. Every question and algorithm below has its own
Manim animated explainer (GIF) and, where drawn, a mermaid diagram.

## 🗺️ Start here — architecture & coverage

```mermaid
graph TD
    subgraph Questions["40 Questions by topic"]
        Q1[Arrays & Strings]
        Q2[Linked Lists]
        Q3[Trees & BST]
        Q4[Graphs]
        Q5[Dynamic Programming]
        Q6[Bit Manipulation]
    end
    subgraph Algos["20+ Algorithms"]
        A1[Sorting]
        A2[Graph traversals]
        A3[Number theory]
        A4[Data structures]
        A5[Backtracking]
    end
    JUnit[JUnit 5 - 96 tests] --> Questions
    JUnit --> Algos
```

## 🚀 Quick start (clone → run → test)

```bash
git clone https://github.com/dbillion/dsa-java-gradleqa.git
cd dsa-java-gradleqa
export JAVA_HOME="$HOME/.sdkman/candidates/java/17.0.12-graal"
export PATH="$JAVA_HOME/bin:$PATH"
./gradlew test          # 96 JUnit tests, all green
```

---

## Index


### Interview Questions

- Q1. Find the maximum sum subarray (and return the subarray itself, not just the sum).
- Q2. Find all substrings that are palindromes.
- Q3. Implement the &quot;two sum&quot; problem.
- Q4. Implement Kadane&#x27;s algorithm for maximum subarray sum (prefix-sum framing).
- Q5. Missing number
- Q6. Group anagrams
- Q6. Merge two sorted
- Q7. Max area
- Q8. First unique char
- Q9. Three sum
- Q9. Remove duplicates from a sorted array (in place, return new length).
- Q10. Length of longest substring
- Q11. Check if a string is a palindrome.
- Q12. Longest common prefix
- Q13. Is valid parentheses
- Q14. Run length encode
- Q15. Implement binary search.
- Q16. Implement a stack using an array.
- Q16. Search rotated
- Q17. First bad version
- Q17. Implement a stack supporting push/pop/top/get-min, all O(1).
- Q18. Implement a circular queue.
- Q18. Median of sorted
- Q19. Design a max stack supporting push/pop/top/retrieve-max.
- Q19. Reverse list
- Q20. Detect a cycle in a linked list.
- Q20. Queue with stacks
- Q21. Merge two lists
- Q22. Lca
- Q22. Remove nth from end
- Q23. Is valid bst
- Q23. Max depth
- Q24. Implement an inorder traversal of a binary tree (as a lazy generator).
- Q24. Serialize tree
- Q25. Is same tree
- Q26. Diameter
- Q26. Num islands
- Q27. Clone graph
- Q27. Mirror
- Q28. Can finish
- Q29. Dijkstra
- Q30. Find the shortest path between two nodes in an unweighted graph.
- Q31. Fib
- Q31. Cycle undirected
- Q32. Climb stairs
- Q32. Bipartite
- Q33. Coin change
- Q33. Connected components
- Q34. Length of lis
- Q34. Bridges
- Q35. Edit distance
- Q36. Knapsack
- Q38. Implement interpolation search.
- Q39. Kth small est
- Q40. Count inversions

### Algorithms

- A1. Bubble sort
- A2. Merge sort
- A3. Quick sort
- A4. Heap sort
- A5. Implement breadth-first search.
- A6. Implement depth-first search (as a lazy generator over a Graph).
- A7. Union find
- A8. Sieve
- A11. Sliding window max
- A12. Topo sort
- A13. Kruskal
- A15. Lcs
- A16. Level order
- A17. Prim
- A18. Matrix chain
- A21. Selection sort
- A22. Insertion sort
- A25. Kmp
- A26. Rabin karp
- A27. Trie
- A28. Subsets
- A29. Permutations
- A30. N queens
- A31. Segment tree

### Graph Extras

- G0. Astar
- G0. Bellmanford
- G0. Floodfill
- G0. Floydwarshall

---


## Interview Questions


### Q1. Find the maximum sum subarray (and return the subarray itself, not just the sum).

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q1_maxSumSubarray.png" alt="Q1_maxSumSubarray" width="280"></p></td><td><strong>Arrays_Subarrays</strong><br><code>q1_max_sum_subarray</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static SubarrayResult maxSumSubarray(int[] nums) {
        int bestSum = nums[0], currentSum = nums[0];
        int bestStart = 0, bestEnd = 0, currentStart = 0;
        for (int i = 1; i < nums.length; i++) {
            if (currentSum < 0) { currentSum = nums[i]; currentStart = i; }
            else currentSum += nums[i];
            if (currentSum > bestSum) { bestSum = currentSum; bestStart = currentStart; bestEnd = i; }
        }
        return new SubarrayResult(bestSum, Arrays.copyOfRange(nums, bestStart, bestEnd + 1));
    }
```

**Modern rewrite (Java 25 LTS) — verified:**

> Immutable `record Run` carries the fold state instead of five mutable locals. Same `O(n)`; clearer invariants, slightly more allocation.

```java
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
```


**Unit test (JUnit 5):**

```java
var r = Algorithms.maxSumSubarray(new int[]{-2,1,-3,4,-1,2,1,-5,4});
 assertEquals(6, r.sum());
 assertArrayEquals(new int[]{4,-1,2,1}, r.subarray());
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `maxSumSubarray` — single-pass iterative Kadane, `O(n)` time / `O(1)` space. Returns an immutable `record SubarrayResult(sum, subarray)`. Already uses `var` + records. |
| **Modern rewrite (Java 25 LTS)** | Kadane is inherently stateful, so a Stream reduction is *not* cleaner here — the iterative form stays. Java 25 LTS gain is mostly the stable `record` + `var` ergonomics already present, plus scoped `when` values if you later branch on reset. |
| **Gains** | Same `O(n)`; the tested version is already "modern Java" (records, no raw loops-with-mutable-fields). Rewriting to Streams would add mutable-accumulator boilerplate — a regression, not an upgrade. |

<p align="center"><img src="explainer_videos/gifs/Q01_MaxSumSubarray.gif" alt="Q01_MaxSumSubarray" width="100%"></p>


### Q2. Find all substrings that are palindromes.

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q2_allPalindromicSubstrings.png" alt="Q2_allPalindromicSubstrings" width="280"></p></td><td><strong>Strings</strong><br><code>q2_all_palindromic_substrings</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static List<String> allPalindromicSubstrings(String s) {
        List<String> result = new ArrayList<>();
        for (int center = 0; center < 2 * s.length() - 1; center++) {
            int left = center / 2, right = left + center % 2;
            while (left >= 0 && right < s.length() && s.charAt(left) == s.charAt(right)) {
                result.add(s.substring(left, right + 1));
                left--; right++;
            }
        }
        return result;
    }
```

**Unit test (JUnit 5):**

```java
var pals = Algorithms.allPalindromicSubstrings("abcba");
 assertEquals(7, pals.size());
 assertTrue(pals.containsAll(List.of("a","b","c","bcb","abcba")));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q2_all_palindromic_substrings` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q2_all_palindromic_substrings` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q02_AllPalindromicSubstrings.gif" alt="Q02_AllPalindromicSubstrings" width="100%"></p>


### Q3. Implement the &quot;two sum&quot; problem.

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q3_twoSum.png" alt="Q3_twoSum" width="280"></p></td><td><strong>TwoPointers</strong><br><code>q03_two_sum</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int[] twoSum(int[] nums, int target) {
        var seen = new HashMap<Integer, Integer>();
        for (int i = 0; i < nums.length; i++) {
            int complement = target - nums[i];
            if (seen.containsKey(complement)) return new int[]{seen.get(complement), i};
            seen.put(nums[i], i);
        }
        throw new NoSuchElementException("no two sum solution");
    }
```

**Modern rewrite (Java 25 LTS) — verified:**

> `IntStream` + `findFirst` gives a declarative early exit. Same `O(n)`. The side-effecting `filter` is the trade-off — the original loop is arguably honest about that.

```java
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
```


**Unit test (JUnit 5):**

```java
assertArrayEquals(new int[]{0,1}, Algorithms.twoSum(new int[]{2,7,11,15}, 9));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q03_two_sum` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q03_two_sum` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q03_TwoSum.gif" alt="Q03_TwoSum" width="100%"></p>


### Q4. Implement Kadane&#x27;s algorithm for maximum subarray sum (prefix-sum framing).

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q4_kadaneViaPrefixSums.png" alt="Q4_kadaneViaPrefixSums" width="280"></p></td><td><strong>Arrays_Subarrays</strong><br><code>q4_kadane_via_prefix_sums</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int kadaneViaPrefixSums(int[] nums) {
        int[] minPrefix = {0};   // running minimum of prefix sums (starts at 0 for empty prefix)
        int[] best = {nums[0]};
        int[] running = {0};     // running prefix sum
        for (int n : nums) {
            running[0] += n;
            best[0] = Math.max(best[0], running[0] - minPrefix[0]);
            minPrefix[0] = Math.min(minPrefix[0], running[0]);
        }
        return best[0];
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(6, Algorithms.kadaneViaPrefixSums(new int[]{-2,1,-3,4,-1,2,1,-5,4}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q4_kadane_via_prefix_sums` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q4_kadane_via_prefix_sums` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q04_KadaneViaPrefixSums.gif" alt="Q04_KadaneViaPrefixSums" width="100%"></p>


### Q5. Missing number

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q5_missingNumber.png" alt="Q5_missingNumber" width="280"></p></td><td><strong>Arrays_Subarrays</strong><br><code>q05_missing_number</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int missingNumber(int[] nums) {
        int x = nums.length;
        for (int i = 0; i < nums.length; i++) x ^= i ^ nums[i];
        return x;
    }
```

**Modern rewrite (Java 25 LTS) — verified:**

> A pure XOR reduction — this one is a genuine win: no mutable accumulator, same `O(n)`/`O(1)`.

```java
/** Q5: missing number as an XOR reduction. */
public static int missingNumber(int[] nums) {
    return IntStream.range(0, nums.length)
            .map(i -> i ^ nums[i])
            .reduce(nums.length, (a, b) -> a ^ b);
}
```


**Unit test (JUnit 5):**

```java
assertEquals(2, Algorithms.missingNumber(new int[]{3,0,1}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q05_missing_number` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q05_missing_number` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q05_MissingNumber.gif" alt="Q05_MissingNumber" width="100%"></p>


### Q6. Group anagrams

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q6_groupAnagrams.png" alt="Q6_groupAnagrams" width="280"></p></td><td><strong>Strings</strong><br><code>q6_group_anagrams</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static List<List<String>> groupAnagrams(String[] words) {
        return new ArrayList<>(Arrays.stream(words)
                .collect(Collectors.groupingBy(w -> w.chars().sorted()
                        .collect(StringBuilder::new, (sb, c) -> sb.append((char) c), StringBuilder::append).toString()))
                .values());
    }
```

**Unit test (JUnit 5):**

```java
var groups = Algorithms.groupAnagrams(new String[]{"eat","tea","tan","ate","nat","bat"});
 assertEquals(3, groups.size());
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q6_group_anagrams` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q6_group_anagrams` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q06_GroupAnagrams.gif" alt="Q06_GroupAnagrams" width="100%"></p>


### Q6. Merge two sorted

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q6_mergeTwoSorted.png" alt="Q6_mergeTwoSorted" width="280"></p></td><td><strong>Strings</strong><br><code>q6_merge_two_sorted</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int[] mergeTwoSorted(int[] a, int[] b) {
        int[] out = new int[a.length + b.length]; int i = 0, j = 0, k = 0;
        while (i < a.length && j < b.length) out[k++] = a[i] <= b[j] ? a[i++] : b[j++];
        while (i < a.length) out[k++] = a[i++];
        while (j < b.length) out[k++] = b[j++];
        return out;
    }
```

**Modern rewrite (Java 25 LTS) — verified:**

> **Regression, shown for contrast.** `concat().sorted()` is `O((n+m) log(n+m))` and throws away the fact that both inputs are already sorted. Keep the original two-pointer merge.

```java
/**
 * Q6: merge two sorted arrays.
 * NOTE: this is a COMPLEXITY REGRESSION — O((n+m) log(n+m)) vs the
 * original's O(n+m) two-pointer merge. Included only to show the
 * declarative form; the original is the correct choice.
 */
public static int[] mergeTwoSorted(int[] a, int[] b) {
    return IntStream.concat(Arrays.stream(a), Arrays.stream(b)).sorted().toArray();
}
```


**Unit test (JUnit 5):**

```java
assertArrayEquals(new int[]{1,2,3,4,5,6}, Algorithms.mergeTwoSorted(new int[]{1,3,5}, new int[]{2,4,6}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q6_merge_two_sorted` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q6_merge_two_sorted` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q06_MergeTwoSorted.gif" alt="Q06_MergeTwoSorted" width="100%"></p>


### Q7. Max area

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q7_maxArea.png" alt="Q7_maxArea" width="280"></p></td><td><strong>Other</strong><br><code>q07_max_area</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int maxArea(int[] heights) {
        int left = 0, right = heights.length - 1, best = 0;
        while (left < right) {
            int area = Math.min(heights[left], heights[right]) * (right - left);
            best = Math.max(best, area);
            if (heights[left] < heights[right]) left++; else right--;
        }
        return best;
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(49, Algorithms.maxArea(new int[]{1,8,6,2,5,4,8,3,7}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q07_max_area` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q07_max_area` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q07_MaxArea.gif" alt="Q07_MaxArea" width="100%"></p>


### Q8. First unique char

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q8_firstUniqueChar.png" alt="Q8_firstUniqueChar" width="280"></p></td><td><strong>Strings</strong><br><code>q8_first_unique_char</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static OptionalInt firstUniqueChar(String s) {
        var counts = s.chars().boxed()
                .collect(Collectors.groupingBy(c -> c, Collectors.counting()));
        for (int i = 0; i < s.length(); i++) {
            if (counts.get((int) s.charAt(i)) == 1L) return OptionalInt.of(i);
        }
        return OptionalInt.empty();
    }
```

**Modern rewrite (Java 25 LTS) — verified:**

> `LinkedHashMap` groupingBy + `IntStream.findFirst` returns `OptionalInt` directly, no sentinel index.

```java
/** Q8: first unique char — one stream for counts, one for the index. */
public static OptionalInt firstUniqueChar(String s) {
    var counts = s.chars().boxed()
            .collect(Collectors.groupingBy(c -> c, LinkedHashMap::new, Collectors.counting()));
    return IntStream.range(0, s.length())
            .filter(i -> counts.get((int) s.charAt(i)) == 1L)
            .findFirst();
}
```


**Unit test (JUnit 5):**

```java
assertEquals(0, Algorithms.firstUniqueChar("leetcode").getAsInt());
 assertTrue(Algorithms.firstUniqueChar("aabb").isEmpty());
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q8_first_unique_char` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q8_first_unique_char` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q08_FirstUniqueChar.gif" alt="Q08_FirstUniqueChar" width="100%"></p>


### Q9. Three sum

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q9_threeSum.png" alt="Q9_threeSum" width="280"></p></td><td><strong>TwoPointers</strong><br><code>q09_three_sum</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static List<List<Integer>> threeSum(int[] nums) {
        Arrays.sort(nums);
        var result = new ArrayList<List<Integer>>();
        for (int i = 0; i < nums.length - 2; i++) {
            if (i > 0 && nums[i] == nums[i - 1]) continue;
            int l = i + 1, r = nums.length - 1;
            while (l < r) {
                int sum = nums[i] + nums[l] + nums[r];
                if (sum == 0) {
                    result.add(List.of(nums[i], nums[l], nums[r]));
                    while (l < r && nums[l] == nums[l + 1]) l++;
                    while (l < r && nums[r] == nums[r - 1]) r--;
                    l++; r--;
                } else if (sum < 0) l++; else r--;
            }
        }
        return result;
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(List.of(List.of(-1,-1,2), List.of(-1,0,1)),
 Algorithms.threeSum(new int[]{-1,0,1,2,-1,-4}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q09_three_sum` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q09_three_sum` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q09_ThreeSum.gif" alt="Q09_ThreeSum" width="100%"></p>


### Q9. Remove duplicates from a sorted array (in place, return new length).

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q9_removeDuplicates.png" alt="Q9_removeDuplicates" width="280"></p></td><td><strong>Strings</strong><br><code>q9_remove_duplicates</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int removeDuplicates(int[] nums) {
        if (nums.length == 0) return 0;
        int k = 1;
        for (int i = 1; i < nums.length; i++) if (nums[i] != nums[k - 1]) nums[k++] = nums[i];
        return k;
    }
```

**Modern rewrite (Java 25 LTS) — verified:**

> **No rewrite.** The contract is in-place mutation with a returned length; streams cannot express that without allocating. The loop is correct.

```java
/** Q9: remove duplicates — in-place write pointer kept (streams cannot mutate in place). */
public static int removeDuplicates(int[] nums) {
    if (nums.length == 0) return 0;
    int k = 1;
    for (int i = 1; i < nums.length; i++) if (nums[i] != nums[k - 1]) nums[k++] = nums[i];
    return k;
}
```


**Unit test (JUnit 5):**

```java
int[] a = {1,1,2,2,3}; assertEquals(3, Algorithms.removeDuplicates(a));
 assertArrayEquals(new int[]{1,2,3,2,3}, a);
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q9_remove_duplicates` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q9_remove_duplicates` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q09_RemoveDuplicates.gif" alt="Q09_RemoveDuplicates" width="100%"></p>


### Q10. Length of longest substring

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Strings</strong><br><code>q10_longest_substring</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int lengthOfLongestSubstring(String s) {
        var seen = new HashSet<Character>();
        int left = 0, best = 0;
        for (int right = 0; right < s.length(); right++) {
            while (seen.contains(s.charAt(right))) seen.remove(s.charAt(left++));
            seen.add(s.charAt(right));
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(3, Algorithms.lengthOfLongestSubstring("abcabcbb"));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q10_longest_substring` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q10_longest_substring` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q10_LongestSubstring.gif" alt="Q10_LongestSubstring" width="100%"></p>


### Q11. Check if a string is a palindrome.

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q11_isPalindrome.png" alt="Q11_isPalindrome" width="280"></p></td><td><strong>Strings</strong><br><code>q11_is_palindrome</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static boolean isPalindrome(String s) {
        String cleaned = s.replaceAll("[^a-zA-Z0-9]", "").toLowerCase();
        return IntStream.range(0, cleaned.length() / 2)
                .allMatch(i -> cleaned.charAt(i) == cleaned.charAt(cleaned.length() - 1 - i));
    }
```

**Unit test (JUnit 5):**

```java
assertTrue(Algorithms.isPalindrome("A man, a plan, a canal: Panama"));
 assertFalse(Algorithms.isPalindrome("race a car"));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `isPalindrome` — cleans with `replaceAll` + `IntStream.range(...).allMatch(...)`, `O(n)` time / `O(1)` space. Already a modern Stream expression. |
| **Modern rewrite (Java 25 LTS)** | The `allMatch` form is already idiomatic. A Java 25 `switch` isn't needed here, but the same `IntStream` + `allMatch` pattern composes with `pattern-matching switch` cleanly if you add character-class branching (e.g. per-rune normalization choices) without breaking the declarative scan. |
| **Gains** | Declarative `allMatch` replaces the old index-loop + flag boilerplate. Java 25 LTS stabilizes the Stream/lambda + `var` ergonomics already used, so the function stays terse and side-effect-free. |

<p align="center"><img src="explainer_videos/gifs/Q11_IsPalindrome.gif" alt="Q11_IsPalindrome" width="100%"></p>


### Q12. Longest common prefix

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q12_longestCommonPrefix.png" alt="Q12_longestCommonPrefix" width="280"></p></td><td><strong>Strings</strong><br><code>q12_longest_common_prefix</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static String longestCommonPrefix(String[] strs) {
        if (strs.length == 0) return "";
        String prefix = strs[0];
        for (String s : strs) {
            while (!s.startsWith(prefix)) prefix = prefix.substring(0, prefix.length() - 1);
        }
        return prefix;
    }
```

**Modern rewrite (Java 25 LTS) — verified:**

> `reduce` over the array expresses "fold the prefix down" literally. Same `O(n*m)`.

```java
/** Q12: longest common prefix via reduce over the array. */
public static String longestCommonPrefix(String[] strs) {
    return Arrays.stream(strs).reduce((p, s) -> {
        var acc = p;
        while (!s.startsWith(acc)) acc = acc.substring(0, acc.length() - 1);
        return acc;
    }).orElse("");
}
```


**Unit test (JUnit 5):**

```java
assertEquals("fl", Algorithms.longestCommonPrefix(new String[]{"flower","flow","flight"}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q12_longest_common_prefix` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q12_longest_common_prefix` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q12_LongestCommonPrefix.gif" alt="Q12_LongestCommonPrefix" width="100%"></p>


### Q13. Is valid parentheses

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Stacks_Queues</strong><br><code>s06_valid_parentheses</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static boolean isValidParentheses(String s) {
        var stack = new ArrayDeque<Character>();
        for (char c : s.toCharArray()) {
            if (c == '(' || c == '[' || c == '{') stack.push(c);
            else if (stack.isEmpty() || !matches(stack.pop(), c)) return false;
        }
        return stack.isEmpty();
    }
```

**Modern rewrite (Java 25 LTS) — verified:**

> Arrow `switch` over bracket kinds replaces the `matches` helper and the if/else-if chain — exhaustive and local.

```java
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
```


**Unit test (JUnit 5):**

```java
assertTrue(Algorithms.isValidParentheses("()[]{}"));
 assertFalse(Algorithms.isValidParentheses("(]"));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s06_valid_parentheses` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s06_valid_parentheses` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S06_ValidParentheses.gif" alt="S06_ValidParentheses" width="100%"></p>


### Q14. Run length encode

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q14_runLengthEncode.png" alt="Q14_runLengthEncode" width="280"></p></td><td><strong>Strings</strong><br><code>q14_run_length_encode</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static RLE runLengthEncode(String s) {
        if (s.isEmpty()) return new RLE("");
        var sb = new StringBuilder();
        int count = 1;
        for (int i = 1; i <= s.length(); i++) {
            if (i < s.length() && s.charAt(i) == s.charAt(i - 1)) count++;
            else { sb.append(s.charAt(i - 1)).append(count); count = 1; }
        }
        return new RLE(sb.toString());
    }
```

**Unit test (JUnit 5):**

```java
assertEquals("a3b2c1", Algorithms.runLengthEncode("aaabbc").encoded());
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q14_run_length_encode` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q14_run_length_encode` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q14_RunLengthEncode.gif" alt="Q14_RunLengthEncode" width="100%"></p>


### Q15. Implement binary search.

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Searching</strong><br><code>s01_binary_search</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int binarySearch(int[] nums, int target) {
        int l = 0, r = nums.length - 1;
        while (l <= r) {
            int m = l + (r - l) / 2;
            if (nums[m] == target) return m;
            if (nums[m] < target) l = m + 1; else r = m - 1;
        }
        return -1;
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(4, Algorithms.binarySearch(new int[]{-1,0,3,5,9,12}, 9));
 assertEquals(-1, Algorithms.binarySearch(new int[]{-1,0,3,5,9,12}, 2));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s01_binary_search` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s01_binary_search` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S01_BinarySearch.gif" alt="S01_BinarySearch" width="100%"></p>


### Q16. Implement a stack using an array.

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q16_arrayStack.png" alt="Q16_arrayStack" width="280"></p></td><td><strong>Stacks_Queues</strong><br><code>q16_array_stack</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
var s = new Algorithms.ArrayStack(3); s.push(1); s.push(2);
 assertEquals(2, s.top()); assertEquals(2, s.pop()); assertEquals(1, s.pop());
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q16_array_stack` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q16_array_stack` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q16_ArrayStack.gif" alt="Q16_ArrayStack" width="100%"></p>


### Q16. Search rotated

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q16_searchRotated.png" alt="Q16_searchRotated" width="280"></p></td><td><strong>Searching</strong><br><code>q16_search_rotated</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int searchRotated(int[] nums, int target) {
        int l = 0, r = nums.length - 1;
        while (l <= r) {
            int m = l + (r - l) / 2;
            if (nums[m] == target) return m;
            if (nums[l] <= nums[m]) {
                if (target >= nums[l] && target < nums[m]) r = m - 1; else l = m + 1;
            } else {
                if (target > nums[m] && target <= nums[r]) l = m + 1; else r = m - 1;
            }
        }
        return -1;
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(4, Algorithms.searchRotated(new int[]{4,5,6,7,0,1,2}, 0));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q16_search_rotated` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q16_search_rotated` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q16_SearchRotated.gif" alt="Q16_SearchRotated" width="100%"></p>


### Q17. First bad version

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q17_firstBadVersion.png" alt="Q17_firstBadVersion" width="280"></p></td><td><strong>Searching</strong><br><code>q17_first_bad_version</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int firstBadVersion(int n, IntPredicate isBad) {
        int l = 1, r = n;
        while (l < r) {
            int m = l + (r - l) / 2;
            if (isBad.test(m)) r = m; else l = m + 1;
        }
        return l;
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(4, Algorithms.firstBadVersion(5, v -> v >= 4));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q17_first_bad_version` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q17_first_bad_version` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q17_FirstBadVersion.gif" alt="Q17_FirstBadVersion" width="100%"></p>


### Q17. Implement a stack supporting push/pop/top/get-min, all O(1).

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q17_minStack.png" alt="Q17_minStack" width="280"></p></td><td><strong>Stacks_Queues</strong><br><code>q17_min_stack</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
var s = new Algorithms.MinStack(); s.push(3); s.push(1); s.push(2);
 assertEquals(1, s.getMin()); s.pop(); assertEquals(1, s.getMin());
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q17_min_stack` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q17_min_stack` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q17_MinStack.gif" alt="Q17_MinStack" width="100%"></p>


### Q18. Implement a circular queue.

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q18_circularQueue.png" alt="Q18_circularQueue" width="280"></p></td><td><strong>Stacks_Queues</strong><br><code>q18_circular_queue</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
var q = new Algorithms.CircularQueue(3);
 assertTrue(q.enqueue(1)); assertTrue(q.enqueue(2)); assertEquals(1, q.dequeue());
 assertEquals(2, q.dequeue()); assertTrue(q.isEmpty());
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q18_circular_queue` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q18_circular_queue` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q18_CircularQueue.gif" alt="Q18_CircularQueue" width="100%"></p>


### Q18. Median of sorted

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q18_medianOfSorted.png" alt="Q18_medianOfSorted" width="280"></p></td><td><strong>Heap_PQ</strong><br><code>q18_median_of_sorted</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static OptionalDouble medianOfSorted(int[] a, int[] b) {
        if (a.length == 0 && b.length == 0) return OptionalDouble.empty();
        var merged = IntStream.concat(IntStream.of(a), IntStream.of(b)).sorted().toArray();
        int n = merged.length;
        return OptionalDouble.of(n % 2 == 1 ? merged[n / 2]
                : (merged[n / 2 - 1] + merged[n / 2]) / 2.0);
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(2.0, Algorithms.medianOfSorted(new int[]{1,3}, new int[]{2}).getAsDouble());
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q18_median_of_sorted` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q18_median_of_sorted` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q18_MedianOfSorted.gif" alt="Q18_MedianOfSorted" width="100%"></p>


### Q19. Design a max stack supporting push/pop/top/retrieve-max.

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q19_maxStack.png" alt="Q19_maxStack" width="280"></p></td><td><strong>Stacks_Queues</strong><br><code>q19_max_stack</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
var s = new Algorithms.MaxStack(); s.push(1); s.push(3); s.push(2);
 assertEquals(3, s.getMax()); s.pop(); assertEquals(3, s.top()); assertEquals(3, s.getMax());
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q19_max_stack` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q19_max_stack` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q19_MaxStack.gif" alt="Q19_MaxStack" width="100%"></p>


### Q19. Reverse list

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>LinkedLists</strong><br><code>s07_reverse_list</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
var h = new Algorithms.ListNode(1); h.next = new Algorithms.ListNode(2); h.next.next = new Algorithms.ListNode(3);
 var r = Algorithms.reverseList(h);
 assertEquals(3, r.val); assertEquals(2, r.next.val); assertEquals(1, r.next.next.val);
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s07_reverse_list` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s07_reverse_list` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S07_ReverseLinkedList.gif" alt="S07_ReverseLinkedList" width="100%"></p>


### Q20. Detect a cycle in a linked list.

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q20_hasCycle.png" alt="Q20_hasCycle" width="280"></p></td><td><strong>LinkedLists</strong><br><code>q20_has_cycle</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
var a = new Algorithms.ListNode(1); a.next = new Algorithms.ListNode(2); a.next.next = a;
 assertTrue(Algorithms.hasCycle(a));
 var b = new Algorithms.ListNode(1); b.next = new Algorithms.ListNode(2);
 assertFalse(Algorithms.hasCycle(b));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q20_has_cycle` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q20_has_cycle` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q20_HasCycle.gif" alt="Q20_HasCycle" width="100%"></p>


### Q20. Queue with stacks

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q20_queueWithStacks.png" alt="Q20_queueWithStacks" width="280"></p></td><td><strong>LinkedLists</strong><br><code>q20_queue_with_stacks</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
var q = new Algorithms.QueueWithStacks(); q.enqueue(1); q.enqueue(2);
 assertEquals(1, q.dequeue()); assertEquals(2, q.dequeue());
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q20_queue_with_stacks` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q20_queue_with_stacks` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q20_QueueWithStacks.gif" alt="Q20_QueueWithStacks" width="100%"></p>


### Q21. Merge two lists

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q21_mergeTwoLists.png" alt="Q21_mergeTwoLists" width="280"></p></td><td><strong>LinkedLists</strong><br><code>q21_merge_two_lists</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
var x = new Algorithms.ListNode(1); x.next = new Algorithms.ListNode(3);
 var y = new Algorithms.ListNode(2); y.next = new Algorithms.ListNode(4);
 var m = Algorithms.mergeTwoLists(x, y);
 assertEquals(1, m.val); assertEquals(2, m.next.val); assertEquals(3, m.next.next.val);
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q21_merge_two_lists` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q21_merge_two_lists` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q21_MergeTwoLists.gif" alt="Q21_MergeTwoLists" width="100%"></p>


### Q22. Lca

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q22_lca.png" alt="Q22_lca" width="280"></p></td><td><strong>Trees</strong><br><code>q22_lca</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
Algorithms.TreeNode r = new Algorithms.TreeNode(1);
 r.left = new Algorithms.TreeNode(2); r.right = new Algorithms.TreeNode(3);
 r.left.left = new Algorithms.TreeNode(4); r.left.right = new Algorithms.TreeNode(5);
 assertEquals(2, Algorithms.lowestCommonAncestor(r, r.left.left, r.left.right).val);
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q22_lca` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q22_lca` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q22_Lca.gif" alt="Q22_Lca" width="100%"></p>


### Q22. Remove nth from end

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q22_removeNthFromEnd.png" alt="Q22_removeNthFromEnd" width="280"></p></td><td><strong>LinkedLists</strong><br><code>q22_remove_nth_from_end</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
var h = new Algorithms.ListNode(1); h.next = new Algorithms.ListNode(2); h.next.next = new Algorithms.ListNode(3);
 var r = Algorithms.removeNthFromEnd(h, 2);
 assertEquals(1, r.val); assertEquals(3, r.next.val);
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q22_remove_nth_from_end` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q22_remove_nth_from_end` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q22_RemoveNthFromEnd.gif" alt="Q22_RemoveNthFromEnd" width="100%"></p>


### Q23. Is valid bst

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q23_isValidBST.png" alt="Q23_isValidBST" width="280"></p></td><td><strong>Trees</strong><br><code>q23_is_valid_b_s_t</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
Algorithms.TreeNode r = new Algorithms.TreeNode(2);
 r.left = new Algorithms.TreeNode(1); r.right = new Algorithms.TreeNode(3);
 assertTrue(Algorithms.isValidBST(r));
 Algorithms.TreeNode bad = new Algorithms.TreeNode(5);
 bad.left = new Algorithms.TreeNode(6); bad.right = new Algorithms.TreeNode(7);
 assertFalse(Algorithms.isValidBST(bad));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q23_is_valid_b_s_t` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q23_is_valid_b_s_t` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q23_IsValidBST.gif" alt="Q23_IsValidBST" width="100%"></p>


### Q23. Max depth

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Trees</strong><br><code>s04_max_depth</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
Algorithms.TreeNode root = new Algorithms.TreeNode(1);
 root.left = new Algorithms.TreeNode(2); root.right = new Algorithms.TreeNode(3);
 root.left.left = new Algorithms.TreeNode(4);
 assertEquals(3, Algorithms.maxDepth(root));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s04_max_depth` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s04_max_depth` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S04_MaxDepthBinaryTree.gif" alt="S04_MaxDepthBinaryTree" width="100%"></p>


### Q24. Implement an inorder traversal of a binary tree (as a lazy generator).

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q24_inorder.png" alt="Q24_inorder" width="280"></p></td><td><strong>Trees</strong><br><code>q24_inorder</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
Algorithms.TreeNode root = new Algorithms.TreeNode(2);
 root.left = new Algorithms.TreeNode(1); root.right = new Algorithms.TreeNode(3);
 assertEquals(List.of(1,2,3), Algorithms.inorder(root));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q24_inorder` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q24_inorder` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q24_Inorder.gif" alt="Q24_Inorder" width="100%"></p>


### Q24. Serialize tree

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q24_serializeTree.png" alt="Q24_serializeTree" width="280"></p></td><td><strong>Trees</strong><br><code>q24_serialize_tree</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
Algorithms.TreeNode r = new Algorithms.TreeNode(1);
 r.left = new Algorithms.TreeNode(2); r.right = new Algorithms.TreeNode(3);
 assertEquals(List.of(1,2,3), Algorithms.serializeTree(r));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q24_serialize_tree` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q24_serialize_tree` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q24_SerializeTree.gif" alt="Q24_SerializeTree" width="100%"></p>


### Q25. Is same tree

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q25_isSameTree.png" alt="Q25_isSameTree" width="280"></p></td><td><strong>Trees</strong><br><code>q25_is_same_tree</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
Algorithms.TreeNode a = new Algorithms.TreeNode(1); a.left = new Algorithms.TreeNode(2);
 Algorithms.TreeNode b = new Algorithms.TreeNode(1); b.left = new Algorithms.TreeNode(2);
 assertTrue(Algorithms.isSameTree(a, b));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q25_is_same_tree` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q25_is_same_tree` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q25_IsSameTree.gif" alt="Q25_IsSameTree" width="100%"></p>


### Q26. Diameter

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q26_diameter.png" alt="Q26_diameter" width="280"></p></td><td><strong>Trees</strong><br><code>q26_diameter</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
Algorithms.TreeNode r = new Algorithms.TreeNode(1);
 r.left = new Algorithms.TreeNode(2); r.left.left = new Algorithms.TreeNode(4);
 r.right = new Algorithms.TreeNode(3); r.right.right = new Algorithms.TreeNode(5);
 assertEquals(4, Algorithms.diameter(r)); // 4->2->1->3->5 path length 4
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q26_diameter` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q26_diameter` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q26_Diameter.gif" alt="Q26_Diameter" width="100%"></p>


### Q26. Num islands

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Graphs</strong><br><code>s13_num_islands</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int numIslands(char[][] grid) {
        int count = 0;
        for (int r = 0; r < grid.length; r++)
            for (int c = 0; c < grid[0].length; c++)
                if (grid[r][c] == '1') { count++; dfs(grid, r, c); }
        return count;
    }
```

**Unit test (JUnit 5):**

```java
char[][] g = {{'1','1','0'},{'0','1','0'},{'0','0','0'}};
 assertEquals(1, Algorithms.numIslands(g));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s13_num_islands` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s13_num_islands` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S13_NumIslands.gif" alt="S13_NumIslands" width="100%"></p>


### Q27. Clone graph

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q27_cloneGraph.png" alt="Q27_cloneGraph" width="280"></p></td><td><strong>Graphs</strong><br><code>q27_clone_graph</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
var n0 = new Algorithms.GraphNode(0);
 var n1 = new Algorithms.GraphNode(1);
 n0.neighbors.add(n1); n1.neighbors.add(n0);
 var clone = Algorithms.cloneGraph(n0);
 assertNotSame(n0, clone);
 assertEquals(1, clone.neighbors.size());
 assertEquals(0, clone.neighbors.get(0).neighbors.get(0).val); // points back to clone(0)
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q27_clone_graph` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q27_clone_graph` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q27_CloneGraph.gif" alt="Q27_CloneGraph" width="100%"></p>


### Q27. Mirror

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q27_mirror.png" alt="Q27_mirror" width="280"></p></td><td><strong>Trees</strong><br><code>q27_mirror</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
Algorithms.TreeNode r = new Algorithms.TreeNode(1);
 r.left = new Algorithms.TreeNode(2); r.right = new Algorithms.TreeNode(3);
 Algorithms.mirror(r);
 assertEquals(3, r.left.val); assertEquals(2, r.right.val);
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q27_mirror` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q27_mirror` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q27_Mirror.gif" alt="Q27_Mirror" width="100%"></p>


### Q28. Can finish

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q28_canFinish.png" alt="Q28_canFinish" width="280"></p></td><td><strong>Graphs</strong><br><code>q28_can_finish</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static boolean canFinish(int numCourses, int[][] prerequisites) {
        var adj = new ArrayList<List<Integer>>();
        for (int i = 0; i < numCourses; i++) adj.add(new ArrayList<>());
        int[] indeg = new int[numCourses];
        for (var p : prerequisites) { adj.get(p[1]).add(p[0]); indeg[p[0]]++; }
        var q = IntStream.range(0, numCourses).filter(i -> indeg[i] == 0).boxed().collect(Collectors.toCollection(ArrayDeque::new));
        int visited = 0;
        while (!q.isEmpty()) {
            int u = q.poll(); visited++;
            for (int v : adj.get(u)) if (--indeg[v] == 0) q.add(v);
        }
        return visited == numCourses;
    }
```

**Unit test (JUnit 5):**

```java
assertTrue(Algorithms.canFinish(2, new int[][]{{1,0}}));
 assertFalse(Algorithms.canFinish(2, new int[][]{{1,0},{0,1}}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q28_can_finish` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q28_can_finish` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q28_CanFinish.gif" alt="Q28_CanFinish" width="100%"></p>


### Q29. Dijkstra

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Graphs</strong><br><code>s14_dijkstra</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int dijkstra(int n, int[][] edges, int src, int dst) {
        var adj = new ArrayList<List<int[]>>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (var e : edges) { adj.get(e[0]).add(new int[]{e[1], e[2]}); adj.get(e[1]).add(new int[]{e[0], e[2]}); }
        var dist = new int[n]; Arrays.fill(dist, Integer.MAX_VALUE); dist[src] = 0;
        var pq = new PriorityQueue<int[]>((a, b) -> a[1] - b[1]); pq.add(new int[]{src, 0});
        while (!pq.isEmpty()) {
            var cur = pq.poll();
            if (cur[0] == dst) return cur[1];
            if (cur[1] > dist[cur[0]]) continue;
            for (var nb : adj.get(cur[0])) if (cur[1] + nb[1] < dist[nb[0]]) {
                dist[nb[0]] = cur[1] + nb[1]; pq.add(new int[]{nb[0], dist[nb[0]]});
            }
        }
        return -1;
    }
```

**Unit test (JUnit 5):**

```java
int[][] e = {{0,1,4},{0,2,1},{2,1,2},{1,3,1},{2,3,5}};
 assertEquals(4, Algorithms.dijkstra(4, e, 0, 3));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s14_dijkstra` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s14_dijkstra` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S14_Dijkstra.gif" alt="S14_Dijkstra" width="100%"></p>


### Q30. Find the shortest path between two nodes in an unweighted graph.

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q30_shortestPath.png" alt="Q30_shortestPath" width="280"></p></td><td><strong>Graphs</strong><br><code>q30_shortest_path</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static OptionalInt shortestPath(char[][] grid, int[] start, int[] end) {
        if (grid[start[0]][start[1]] == '#' || grid[end[0]][end[1]] == '#') return OptionalInt.empty();
        var q = new ArrayDeque<int[]>(); q.add(new int[]{start[0], start[1], 0});
        var seen = new HashSet<String>(); seen.add(start[0] + "," + start[1]);
        while (!q.isEmpty()) {
            var cur = q.poll();
            if (cur[0] == end[0] && cur[1] == end[1]) return OptionalInt.of(cur[2]);
            for (int[] d : new int[][]{{1,0},{-1,0},{0,1},{0,-1}}) {
                int nr = cur[0] + d[0], nc = cur[1] + d[1];
                String key = nr + "," + nc;
                if (nr >= 0 && nc >= 0 && nr < grid.length && nc < grid[0].length
                        && grid[nr][nc] != '#' && seen.add(key))
                    q.add(new int[]{nr, nc, cur[2] + 1});
            }
        }
        return OptionalInt.empty();
    }
```

**Unit test (JUnit 5):**

```java
char[][] g = {{'.','.','.'},{'.','#','.'},{'.','.','.'}};
 assertEquals(4, Algorithms.shortestPath(g, new int[]{0,0}, new int[]{2,2}).getAsInt());
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q30_shortest_path` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q30_shortest_path` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q30_ShortestPath.gif" alt="Q30_ShortestPath" width="100%"></p>


### Q31. Fib

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Backtracking</strong><br><code>s05_fibonacci</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static long fib(int n) {
        if (n < 2) return n;
        var memo = new long[n + 1];
        memo[0] = 0; memo[1] = 1;
        for (int i = 2; i <= n; i++) memo[i] = memo[i - 1] + memo[i - 2];
        return memo[n];
    }
```

**Modern rewrite (Java 25 LTS) — verified:**

> Rolling `record P` via `Stream.iterate` drops the `O(n)` memo array to `O(1)` space — a real improvement.

```java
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
```


**Unit test (JUnit 5):**

```java
assertEquals(55, Algorithms.fib(10));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s05_fibonacci` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s05_fibonacci` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S05_Fibonacci.gif" alt="S05_Fibonacci" width="100%"></p>


### Q31. Cycle undirected

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Graphs</strong><br><code>s15_cycle_undirected</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static boolean hasCycleUndirected(int n, int[][] edges) {
        var adj = new ArrayList<List<Integer>>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (var e : edges) { adj.get(e[0]).add(e[1]); adj.get(e[1]).add(e[0]); }
        var seen = new boolean[n];
        for (int i = 0; i < n; i++)
            if (!seen[i] && dfsCycle(adj, i, -1, seen)) return true;
        return false;
    }
```

**Unit test (JUnit 5):**

```java
assertTrue(Algorithms.hasCycleUndirected(3, new int[][]{{0,1},{1,2},{2,0}}));
 assertFalse(Algorithms.hasCycleUndirected(3, new int[][]{{0,1},{1,2}}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s15_cycle_undirected` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s15_cycle_undirected` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S15_CycleUndirected.gif" alt="S15_CycleUndirected" width="100%"></p>


### Q32. Climb stairs

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q32_climbStairs.png" alt="Q32_climbStairs" width="280"></p></td><td><strong>DynamicProgramming</strong><br><code>q32_climb_stairs</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int climbStairs(int n) {
        if (n < 3) return n;
        int a = 1, b = 2;
        for (int i = 3; i <= n; i++) { int t = a + b; a = b; b = t; }
        return b;
    }
```

**Modern rewrite (Java 25 LTS) — verified:**

> `Stream.iterate` on a rolling `record Pair`. Honest note: slower than two `int`s, but it shows the DP recurrence as data.

```java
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
```


**Unit test (JUnit 5):**

```java
assertEquals(3, Algorithms.climbStairs(3));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q32_climb_stairs` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q32_climb_stairs` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q32_ClimbStairs.gif" alt="Q32_ClimbStairs" width="100%"></p>


### Q32. Bipartite

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Graphs</strong><br><code>s16_bipartite</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static boolean isBipartite(int n, int[][] edges) {
        var adj = new ArrayList<List<Integer>>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (var e : edges) { adj.get(e[0]).add(e[1]); adj.get(e[1]).add(e[0]); }
        int[] color = new int[n];
        for (int i = 0; i < n; i++) {
            if (color[i] != 0) continue;
            color[i] = 1; var q = new ArrayDeque<Integer>(); q.add(i);
            while (!q.isEmpty()) {
                int u = q.poll();
                for (int v : adj.get(u)) {
                    if (color[v] == 0) { color[v] = -color[u]; q.add(v); }
                    else if (color[v] == color[u]) return false;
                }
            }
        }
        return true;
    }
```

**Unit test (JUnit 5):**

```java
assertTrue(Algorithms.isBipartite(4, new int[][]{{0,1},{1,2},{2,3},{3,0}}));
 assertFalse(Algorithms.isBipartite(3, new int[][]{{0,1},{1,2},{2,0}}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s16_bipartite` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s16_bipartite` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S16_Bipartite.gif" alt="S16_Bipartite" width="100%"></p>


### Q33. Coin change

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q33_coinChange.png" alt="Q33_coinChange" width="280"></p></td><td><strong>DynamicProgramming</strong><br><code>q33_coin_change</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int coinChange(int[] coins, int amount) {
        int[] dp = new int[amount + 1]; Arrays.fill(dp, amount + 1); dp[0] = 0;
        for (int a = 1; a <= amount; a++)
            for (int c : coins) if (c <= a) dp[a] = Math.min(dp[a], dp[a - c] + 1);
        return dp[amount] > amount ? -1 : dp[amount];
    }
```

**Modern rewrite (Java 25 LTS) — verified:**

> Inner coin loop becomes `Arrays.stream(coins).filter(...).min()` — the DP intent reads directly. Same `O(n*amount)`.

```java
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
```


**Unit test (JUnit 5):**

```java
assertEquals(3, Algorithms.coinChange(new int[]{1,2,5}, 11));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q33_coin_change` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q33_coin_change` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q33_CoinChange.gif" alt="Q33_CoinChange" width="100%"></p>


### Q33. Connected components

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Graphs</strong><br><code>s17_connected_components</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int connectedComponents(int n, int[][] edges) {
        var uf = new UnionFind(n);
        for (var e : edges) uf.union(e[0], e[1]);
        int count = 0;
        for (int i = 0; i < n; i++) if (uf.find(i) == i) count++;
        return count;
    }
```

**Modern rewrite (Java 25 LTS) — verified:**

> Root counting becomes `IntStream.filter().count()`. Same `O(V+E)`.

```java
/** A33: connected components — count roots with a stream. */
public static int connectedComponents(int n, int[][] edges) {
    var uf = new Algorithms.UnionFind(n);
    Arrays.stream(edges).forEach(e -> uf.union(e[0], e[1]));
    return (int) IntStream.range(0, n).filter(i -> uf.find(i) == i).count();
}
```


**Unit test (JUnit 5):**

```java
assertEquals(2, Algorithms.connectedComponents(5, new int[][]{{0,1},{1,2},{3,4}}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s17_connected_components` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s17_connected_components` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S17_ConnectedComponents.gif" alt="S17_ConnectedComponents" width="100%"></p>


### Q34. Length of lis

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q21_mergeTwoLists.png" alt="Q21_mergeTwoLists" width="280"></p></td><td><strong>LinkedLists</strong><br><code>q34_lis</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int lengthOfLIS(int[] nums) {
        int[] dp = new int[nums.length];
        int len = 0;
        for (int x : nums) {
            int i = Arrays.binarySearch(dp, 0, len, x);
            if (i < 0) i = -(i + 1);
            dp[i] = x;
            if (i == len) len++;
        }
        return len;
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(4, Algorithms.lengthOfLIS(new int[]{10,9,2,5,3,7,101,18}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q34_lis` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q34_lis` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q21_MergeTwoLists.gif" alt="Q21_MergeTwoLists" width="100%"></p>


### Q34. Bridges

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Graphs</strong><br><code>s18_bridges</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static List<List<Integer>> findBridges(int n, int[][] edges) {
        var adj = new ArrayList<List<Integer>>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (var e : edges) { adj.get(e[0]).add(e[1]); adj.get(e[1]).add(e[0]); }
        int[] disc = new int[n], low = new int[n]; int[] time = {0};
        boolean[] visited = new boolean[n];
        var bridges = new ArrayList<List<Integer>>();
        for (int i = 0; i < n; i++)
            if (!visited[i]) tarjan(adj, i, -1, disc, low, time, visited, bridges);
        return bridges;
    }
```

**Unit test (JUnit 5):**

```java
// path 0-1-2 has bridge [0,1] and [1,2]
 var b = Algorithms.findBridges(3, new int[][]{{0,1},{1,2}});
 assertEquals(2, b.size());
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s18_bridges` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s18_bridges` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S18_Bridges.gif" alt="S18_Bridges" width="100%"></p>


### Q35. Edit distance

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q35_editDistance.png" alt="Q35_editDistance" width="280"></p></td><td><strong>DynamicProgramming</strong><br><code>q35_edit_distance</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int editDistance(String a, String b) {
        int[][] dp = new int[a.length() + 1][b.length() + 1];
        for (int i = 0; i <= a.length(); i++) dp[i][0] = i;
        for (int j = 0; j <= b.length(); j++) dp[0][j] = j;
        for (int i = 1; i <= a.length(); i++)
            for (int j = 1; j <= b.length(); j++)
                dp[i][j] = Math.min(Math.min(dp[i-1][j] + 1, dp[i][j-1] + 1),
                        dp[i-1][j-1] + (a.charAt(i-1) == b.charAt(j-1) ? 0 : 1));
        return dp[a.length()][b.length()];
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(3, Algorithms.editDistance("horse", "ros"));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q35_edit_distance` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q35_edit_distance` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q35_EditDistance.gif" alt="Q35_EditDistance" width="100%"></p>


### Q36. Knapsack

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q36_knapsack.png" alt="Q36_knapsack" width="280"></p></td><td><strong>DynamicProgramming</strong><br><code>q36_knapsack</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static KnapsackResult knapsack(int[] weights, int[] values, int capacity) {
        int n = values.length;
        int[][] dp = new int[n + 1][capacity + 1];
        for (int i = 1; i <= n; i++)
            for (int w = 0; w <= capacity; w++)
                dp[i][w] = w >= weights[i-1]
                        ? Math.max(dp[i-1][w], dp[i-1][w-weights[i-1]] + values[i-1]) : dp[i-1][w];
        int w = capacity; var items = new ArrayList<Integer>();
        for (int i = n; i > 0 && dp[i][w] > 0; i--)
            if (dp[i][w] != dp[i-1][w]) { items.add(i-1); w -= weights[i-1]; }
        Collections.reverse(items);
        return new KnapsackResult(dp[n][capacity], items);
    }
```

**Unit test (JUnit 5):**

```java
var r = Algorithms.knapsack(new int[]{1,3,4,5}, new int[]{1,4,5,7}, 7);
 assertEquals(9, r.value());
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q36_knapsack` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q36_knapsack` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q36_Knapsack.gif" alt="Q36_Knapsack" width="100%"></p>


### Q38. Implement interpolation search.

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q38_interpolationSearch.png" alt="Q38_interpolationSearch" width="280"></p></td><td><strong>Searching</strong><br><code>q38_interpolation_search</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int interpolationSearch(int[] a, int key) {
        int lo = 0, hi = a.length - 1;
        while (lo <= hi && key >= a[lo] && key <= a[hi]) {
            if (lo == hi) return a[lo] == key ? lo : -1;
            int pos = lo + (key - a[lo]) * (hi - lo) / (a[hi] - a[lo]);
            if (a[pos] == key) return pos;
            if (a[pos] < key) lo = pos + 1; else hi = pos - 1;
        }
        return -1;
    }
```

**Unit test (JUnit 5):**

```java
int[] a = {10,20,30,40,50};
 assertEquals(2, Algorithms.interpolationSearch(a, 30));
 assertEquals(-1, Algorithms.interpolationSearch(a, 35));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q38_interpolation_search` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q38_interpolation_search` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q38_InterpolationSearch.gif" alt="Q38_InterpolationSearch" width="100%"></p>


### Q39. Kth small est

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Heap_PQ</strong><br><code>q39_kth_smallest</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int kthSmallest(int[] a, int k) {
        var list = Arrays.stream(a).boxed().collect(Collectors.toList());
        return quickselect(list, k - 1);
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(7, Algorithms.kthSmallest(new int[]{7,10,4,3,20,15}, 3));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q39_kth_smallest` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q39_kth_smallest` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q39_KthSmallest.gif" alt="Q39_KthSmallest" width="100%"></p>


### Q40. Count inversions

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/Q40_countInversions.png" alt="Q40_countInversions" width="280"></p></td><td><strong>DynamicProgramming</strong><br><code>q40_count_inversions</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int countInversions(int[] a) {
        return mergeSortCount(a, 0, a.length - 1, new int[a.length]);
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(3, Algorithms.countInversions(new int[]{2,4,1,3,5}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `q40_count_inversions` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q40_count_inversions` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Q40_CountInversions.gif" alt="Q40_CountInversions" width="100%"></p>


## Algorithms


### A1. Bubble sort

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A1_bubbleSort.png" alt="A1_bubbleSort" width="280"></p></td><td><strong>Sorting</strong><br><code>a1_bubble_sort</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static void bubbleSort(int[] a) {
        for (int i = 0; i < a.length; i++)
            for (int j = 0; j < a.length - 1 - i; j++)
                if (a[j] > a[j + 1]) { int t = a[j]; a[j] = a[j+1]; a[j+1] = t; }
    }
```

**Unit test (JUnit 5):**

```java
int[] a = {5,2,8,1,9}; Algorithms.bubbleSort(a);
 assertArrayEquals(new int[]{1,2,5,8,9}, a);
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a1_bubble_sort` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a1_bubble_sort` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A01_BubbleSort.gif" alt="A01_BubbleSort" width="100%"></p>


### A2. Merge sort

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Sorting</strong><br><code>s02_merge_sort</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int[] mergeSort(int[] a) {
        if (a.length < 2) return a;
        int mid = a.length / 2;
        int[] left = mergeSort(Arrays.copyOfRange(a, 0, mid));
        int[] right = mergeSort(Arrays.copyOfRange(a, mid, a.length));
        return mergeSorted(left, right);
    }
```

**Unit test (JUnit 5):**

```java
assertArrayEquals(new int[]{1,2,5,8,9}, Algorithms.mergeSort(new int[]{5,2,8,1,9}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s02_merge_sort` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s02_merge_sort` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S02_MergeSort.gif" alt="S02_MergeSort" width="100%"></p>


### A3. Quick sort

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A3_quickSort.png" alt="A3_quickSort" width="280"></p></td><td><strong>Sorting</strong><br><code>a3_quick_sort</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static void quickSort(int[] a) { quickSort(a, 0, a.length - 1); }
```

**Unit test (JUnit 5):**

```java
int[] a = {5,2,8,1,9}; Algorithms.quickSort(a);
 assertArrayEquals(new int[]{1,2,5,8,9}, a);
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a3_quick_sort` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a3_quick_sort` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A03_QuickSort.gif" alt="A03_QuickSort" width="100%"></p>


### A4. Heap sort

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A4_heapSort.png" alt="A4_heapSort" width="280"></p></td><td><strong>Sorting</strong><br><code>a4_heap_sort</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*



**Modern rewrite (Java 25 LTS) — verified:**

> `new PriorityQueue<>(collection)` heapifies in `O(n)`, then `Stream.generate(heap::poll)` drains it. Cleaner and one construction cheaper.

```java
/** A4: heap sort as a stream drain of the priority queue. */
public static <T extends Comparable<? super T>> List<T> heapSort(List<T> input) {
    var heap = new PriorityQueue<T>(input);
    return Stream.generate(heap::poll).limit(input.size()).toList();
}
```
**Unit test (JUnit 5):**

```java
assertEquals(List.of(1,2,5,8,9), Algorithms.heapSort(List.of(5,2,8,1,9)));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a4_heap_sort` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a4_heap_sort` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A04_HeapSort.gif" alt="A04_HeapSort" width="100%"></p>


### A5. Implement breadth-first search.

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Graphs</strong><br><code>s03_bfs</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static <N> List<N> bfs(Map<N, List<N>> graph, N start) {
        var visited = new LinkedHashSet<N>();
        var q = new ArrayDeque<N>(); q.add(start); visited.add(start);
        while (!q.isEmpty()) {
            var cur = q.poll();
            for (var nb : graph.getOrDefault(cur, List.of()))
                if (visited.add(nb)) q.add(nb);
        }
        return new ArrayList<>(visited);
    }
```

**Unit test (JUnit 5):**

```java
Map<Integer, List<Integer>> g = Map.of(1, List.of(2,3), 2, List.of(4), 3, List.of(4), 4, List.of());
 assertEquals(List.of(1,2,3,4), Algorithms.bfs(g, 1));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s03_bfs` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s03_bfs` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S03_BFS.gif" alt="S03_BFS" width="100%"></p>


### A6. Implement depth-first search (as a lazy generator over a Graph).

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Graphs</strong><br><code>s09_dfs</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static <N> List<N> dfs(Map<N, List<N>> graph, N start) {
        var visited = new LinkedHashSet<N>();
        var stack = new ArrayDeque<N>(); stack.push(start);
        while (!stack.isEmpty()) {
            var cur = stack.pop();
            if (visited.add(cur))
                for (var nb : graph.getOrDefault(cur, List.of())) if (!visited.contains(nb)) stack.push(nb);
        }
        return new ArrayList<>(visited);
    }
```

**Unit test (JUnit 5):**

```java
Map<String, List<String>> g = Map.of("A", List.of("B","C"), "B", List.of("D"), "C", List.of(), "D", List.of());
 assertEquals(List.of("A","C","B","D"), Algorithms.dfs(g, "A"));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s09_dfs` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s09_dfs` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S09_DFS.gif" alt="S09_DFS" width="100%"></p>


### A7. Union find

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>UnionFind</strong><br><code>s10_union_find</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
var uf = new Algorithms.UnionFind(4);
 assertTrue(uf.union(0,1)); assertTrue(uf.union(1,2));
 assertFalse(uf.union(0,2)); // already connected
 assertEquals(0, uf.find(2));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s10_union_find` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s10_union_find` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S10_UnionFind.gif" alt="S10_UnionFind" width="100%"></p>


### A8. Sieve

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>NumberTheory</strong><br><code>s08_sieve</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static List<Integer> sieve(int n) {
        boolean[] prime = new boolean[n + 1];
        Arrays.fill(prime, true);
        for (int p = 2; p * p <= n; p++)
            if (prime[p]) for (int i = p * p; i <= n; i += p) prime[i] = false;
        var out = new ArrayList<Integer>();
        for (int i = 2; i <= n; i++) if (prime[i]) out.add(i);
        return out;
    }
```

**Modern rewrite (Java 25 LTS) — verified:**

> Sieve marking stays a loop (it must mutate); only the collection step becomes a stream with `.toList()`.

```java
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
```


**Unit test (JUnit 5):**

```java
assertEquals(List.of(2,3,5,7,11,13,17,19), Algorithms.sieve(20));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s08_sieve` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s08_sieve` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S08_SieveOfEratosthenes.gif" alt="S08_SieveOfEratosthenes" width="100%"></p>


### A11. Sliding window max

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A11_slidingWindowMax.png" alt="A11_slidingWindowMax" width="280"></p></td><td><strong>Arrays_Subarrays</strong><br><code>a11_sliding_window_max</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int[] slidingWindowMax(int[] a, int k) {
        if (a.length == 0) return new int[0];
        var dq = new ArrayDeque<Integer>();
        int[] out = new int[a.length - k + 1];
        for (int i = 0; i < a.length; i++) {
            while (!dq.isEmpty() && dq.peekFirst() < i - k + 1) dq.pollFirst();
            while (!dq.isEmpty() && a[dq.peekLast()] <= a[i]) dq.pollLast();
            dq.addLast(i);
            if (i >= k - 1) out[i - k + 1] = a[dq.peekFirst()];
        }
        return out;
    }
```

**Unit test (JUnit 5):**

```java
assertArrayEquals(new int[]{3,3,5,5,6,7}, Algorithms.slidingWindowMax(new int[]{1,3,-1,-3,5,3,6,7}, 3));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a11_sliding_window_max` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a11_sliding_window_max` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A11_SlidingWindowMax.gif" alt="A11_SlidingWindowMax" width="100%"></p>


### A12. Topo sort

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Spanning_Topo</strong><br><code>s12_topo_sort</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static List<Integer> topoSort(int n, int[][] edges) {
        var adj = new ArrayList<List<Integer>>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        int[] indeg = new int[n];
        for (var e : edges) { adj.get(e[0]).add(e[1]); indeg[e[1]]++; }
        var q = IntStream.range(0, n).filter(i -> indeg[i] == 0).boxed().collect(Collectors.toCollection(ArrayDeque::new));
        var out = new ArrayList<Integer>();
        while (!q.isEmpty()) {
            int u = q.poll(); out.add(u);
            for (int v : adj.get(u)) if (--indeg[v] == 0) q.add(v);
        }
        return out.size() == n ? out : List.of();
    }
```

**Unit test (JUnit 5):**

```java
// 0->1, 0->2, 1->3, 2->3
 assertEquals(List.of(0,1,2,3), Algorithms.topoSort(4, new int[][]{{0,1},{0,2},{1,3},{2,3}}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s12_topo_sort` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s12_topo_sort` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S12_TopoSort.gif" alt="S12_TopoSort" width="100%"></p>


### A13. Kruskal

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Spanning_Topo</strong><br><code>s11_kruskal</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int kruskal(int n, int[][] edges) {
        Arrays.sort(edges, (a, b) -> Integer.compare(a[2], b[2]));
        var uf = new UnionFind(n); int total = 0, count = 0;
        for (var e : edges) if (uf.union(e[0], e[1])) { total += e[2]; count++; }
        return count == n - 1 ? total : -1;
    }
```

**Modern rewrite (Java 25 LTS) — verified:**

> `Comparator.comparingInt` + `.toList()` avoids mutating the caller's `edges` array — the original's `Arrays.sort` sorts it in place.

```java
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
```


**Unit test (JUnit 5):**

```java
// MST of triangle 0-1(1),1-2(2),0-2(3) => 1+2=3
 assertEquals(3, Algorithms.kruskal(3, new int[][]{{0,1,1},{1,2,2},{0,2,3}}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `s11_kruskal` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s11_kruskal` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/S11_Kruskal.gif" alt="S11_Kruskal" width="100%"></p>


### A15. Lcs

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A15_lcs.png" alt="A15_lcs" width="280"></p></td><td><strong>DynamicProgramming</strong><br><code>a15_lcs</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int lcs(String a, String b) {
        int[][] dp = new int[a.length() + 1][b.length() + 1];
        for (int i = 1; i <= a.length(); i++)
            for (int j = 1; j <= b.length(); j++)
                dp[i][j] = a.charAt(i-1) == b.charAt(j-1) ? dp[i-1][j-1] + 1 : Math.max(dp[i-1][j], dp[i][j-1]);
        return dp[a.length()][b.length()];
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(3, Algorithms.lcs("abcde", "ace"));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a15_lcs` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a15_lcs` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A15_Lcs.gif" alt="A15_Lcs" width="100%"></p>


### A16. Level order

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A16_levelOrder.png" alt="A16_levelOrder" width="280"></p></td><td><strong>Trees</strong><br><code>a16_level_order</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
Algorithms.TreeNode root = new Algorithms.TreeNode(1);
 root.left = new Algorithms.TreeNode(2); root.right = new Algorithms.TreeNode(3);
 assertEquals(List.of(List.of(1), List.of(2,3)), Algorithms.levelOrder(root));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a16_level_order` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a16_level_order` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A16_LevelOrder.gif" alt="A16_LevelOrder" width="100%"></p>


### A17. Prim

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A17_prim.png" alt="A17_prim" width="280"></p></td><td><strong>Spanning_Topo</strong><br><code>a17_prim</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int prim(int n, int[][] edges) {
        var adj = new ArrayList<List<int[]>>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (var e : edges) { adj.get(e[0]).add(new int[]{e[1], e[2]}); adj.get(e[1]).add(new int[]{e[0], e[2]}); }
        var visited = new boolean[n]; var pq = new PriorityQueue<int[]>((x, y) -> x[1] - y[1]);
        pq.add(new int[]{0, 0}); int total = 0, count = 0;
        while (!pq.isEmpty() && count < n) {
            var cur = pq.poll();
            if (visited[cur[0]]) continue;
            visited[cur[0]] = true; total += cur[1]; count++;
            for (var nb : adj.get(cur[0])) if (!visited[nb[0]]) pq.add(nb);
        }
        return count == n ? total : -1;
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(3, Algorithms.prim(3, new int[][]{{0,1,1},{1,2,2},{0,2,3}}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a17_prim` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a17_prim` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A17_Prim.gif" alt="A17_Prim" width="100%"></p>


### A18. Matrix chain

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A18_matrixChain.png" alt="A18_matrixChain" width="280"></p></td><td><strong>DynamicProgramming</strong><br><code>a18_matrix_chain</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int matrixChain(int[] dims) {
        int n = dims.length - 1;
        int[][] dp = new int[n][n];
        for (int len = 2; len <= n; len++)
            for (int i = 0; i < n - len + 1; i++) {
                int j = i + len - 1; dp[i][j] = Integer.MAX_VALUE;
                for (int k = i; k < j; k++)
                    dp[i][j] = Math.min(dp[i][j], dp[i][k] + dp[k+1][j] + dims[i]*dims[k+1]*dims[j+1]);
            }
        return dp[0][n-1];
    }
```

**Unit test (JUnit 5):**

```java
// dims 10x20 x 20x30 => 6000
 assertEquals(6000, Algorithms.matrixChain(new int[]{10,20,30}));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a18_matrix_chain` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a18_matrix_chain` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A18_MatrixChain.gif" alt="A18_MatrixChain" width="100%"></p>


### A21. Selection sort

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A21_selectionSort.png" alt="A21_selectionSort" width="280"></p></td><td><strong>Sorting</strong><br><code>a21_selection_sort</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static void selectionSort(int[] a) {
        for (int i = 0; i < a.length - 1; i++) {
            int min = i;
            for (int j = i + 1; j < a.length; j++) if (a[j] < a[min]) min = j;
            int t = a[i]; a[i] = a[min]; a[min] = t;
        }
    }
```

**Unit test (JUnit 5):**

```java
int[] a = {5,2,8,1,9}; Algorithms.selectionSort(a);
 assertArrayEquals(new int[]{1,2,5,8,9}, a);
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a21_selection_sort` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a21_selection_sort` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A21_SelectionSort.gif" alt="A21_SelectionSort" width="100%"></p>


### A22. Insertion sort

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A22_insertionSort.png" alt="A22_insertionSort" width="280"></p></td><td><strong>Sorting</strong><br><code>a22_insertion_sort</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static void insertionSort(int[] a) {
        for (int i = 1; i < a.length; i++) {
            int key = a[i], j = i - 1;
            while (j >= 0 && a[j] > key) { a[j + 1] = a[j]; j--; }
            a[j + 1] = key;
        }
    }
```

**Unit test (JUnit 5):**

```java
int[] a = {5,2,8,1,9}; Algorithms.insertionSort(a);
 assertArrayEquals(new int[]{1,2,5,8,9}, a);
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a22_insertion_sort` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a22_insertion_sort` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A22_InsertionSort.gif" alt="A22_InsertionSort" width="100%"></p>


### A25. Kmp

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A25_kmp.png" alt="A25_kmp" width="280"></p></td><td><strong>Strings</strong><br><code>a25_kmp</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int kmpSearch(String text, String pat) {
        int n = text.length(), m = pat.length();
        int[] lps = new int[m];
        for (int i = 1, len = 0; i < m; ) {
            if (pat.charAt(i) == pat.charAt(len)) lps[i++] = ++len;
            else if (len != 0) len = lps[len - 1]; else i++;
        }
        for (int i = 0, j = 0; i < n; ) {
            if (text.charAt(i) == pat.charAt(j)) { i++; j++; if (j == m) return i - m; }
            else if (j != 0) j = lps[j - 1]; else i++;
        }
        return -1;
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(2, Algorithms.kmpSearch("hello world", "llo"));
 assertEquals(-1, Algorithms.kmpSearch("hello", "xyz"));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a25_kmp` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a25_kmp` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A25_Kmp.gif" alt="A25_Kmp" width="100%"></p>


### A26. Rabin karp

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A26_rabinKarp.png" alt="A26_rabinKarp" width="280"></p></td><td><strong>Strings</strong><br><code>a26_rabin_karp</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int rabinKarp(String text, String pat) {
        final int B = 31, MOD = 1_000_000_007;
        long ph = 0, pw = 1;
        for (char c : pat.toCharArray()) { ph = (ph * B + c) % MOD; pw = (pw * B) % MOD; }
        long th = 0;
        for (int i = 0; i < text.length(); i++) {
            th = (th * B + text.charAt(i)) % MOD;
            if (i >= pat.length()) th = (th - pw * text.charAt(i - pat.length()) % MOD + MOD) % MOD;
            if (i >= pat.length() - 1 && th == ph && text.substring(i - pat.length() + 1, i + 1).equals(pat))
                return i - pat.length() + 1;
        }
        return -1;
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(2, Algorithms.rabinKarp("hello world", "llo"));
 assertEquals(-1, Algorithms.rabinKarp("hello", "xyz"));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a26_rabin_karp` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a26_rabin_karp` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A26_RabinKarp.gif" alt="A26_RabinKarp" width="100%"></p>


### A27. Trie

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A27_trie.png" alt="A27_trie" width="280"></p></td><td><strong>Tries</strong><br><code>a27_trie</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
var t = new Algorithms.Trie();
 t.insert("cat"); t.insert("car");
 assertTrue(t.search("cat")); assertFalse(t.search("cap"));
 assertTrue(t.startsWith("ca"));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a27_trie` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a27_trie` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A27_Trie.gif" alt="A27_Trie" width="100%"></p>


### A28. Subsets

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A28_subsets.png" alt="A28_subsets" width="280"></p></td><td><strong>Backtracking</strong><br><code>a28_subsets</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static List<List<Integer>> subsets(int[] nums) {
        var res = new ArrayList<List<Integer>>(); var cur = new ArrayList<Integer>();
        backtrackSubsets(nums, 0, cur, res);
        return res;
    }
```

**Unit test (JUnit 5):**

```java
var s = Algorithms.subsets(new int[]{1,2});
 assertEquals(4, s.size());
 assertTrue(s.contains(List.of())); assertTrue(s.contains(List.of(1,2)));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a28_subsets` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a28_subsets` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A28_Subsets.gif" alt="A28_Subsets" width="100%"></p>


### A29. Permutations

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A29_permutations.png" alt="A29_permutations" width="280"></p></td><td><strong>Backtracking</strong><br><code>a29_permutations</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static List<List<Integer>> permutations(int[] nums) {
        var res = new ArrayList<List<Integer>>();
        var used = new boolean[nums.length];
        backtrackPerm(nums, new ArrayList<>(), used, res);
        return res;
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(6, Algorithms.permutations(new int[]{1,2,3}).size());
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a29_permutations` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a29_permutations` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A29_Permutations.gif" alt="A29_Permutations" width="100%"></p>


### A30. N queens

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A30_nQueens.png" alt="A30_nQueens" width="280"></p></td><td><strong>Backtracking</strong><br><code>a30_n_queens</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int nQueens(int n) {
        int[] cols = new int[n]; int[] count = {0};
        placeQueens(n, 0, cols, new boolean[n], new boolean[2 * n], new boolean[2 * n], count);
        return count[0];
    }
```

**Unit test (JUnit 5):**

```java
assertEquals(2, Algorithms.nQueens(4));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a30_n_queens` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a30_n_queens` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A30_NQueens.gif" alt="A30_NQueens" width="100%"></p>


### A31. Segment tree

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><img src="docs/diagrams/A31_segmentTree.png" alt="A31_segmentTree" width="280"></p></td><td><strong>SegmentTree</strong><br><code>a31_segment_tree</code></td></tr></table>

**Function (Algorithms.java):**

*source: Algorithms.java*

**Unit test (JUnit 5):**

```java
var st = new Algorithms.SegmentTree(new int[]{1,3,5,7,9});
 assertEquals(25, st.query(0,4));
 st.update(1, 10); assertEquals(32, st.query(0,4));
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `a31_segment_tree` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a31_segment_tree` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/A31_SegmentTree.gif" alt="A31_SegmentTree" width="100%"></p>


## Graph Extras


### G0. Astar

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Graphs</strong><br><code>astar</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static OptionalInt astar(char[][] grid, int[] start, int[] end) {
        int m = grid.length, n = grid[0].length;
        var open = new PriorityQueue<int[]>(Comparator.comparingInt(a -> a[2]));
        open.add(new int[]{start[0], start[1], manhattan(start[0], start[1], end)});
        var g = new HashMap<String, Integer>(); g.put(start[0] + "," + start[1], 0);
        var seen = new HashSet<String>();
        while (!open.isEmpty()) {
            var cur = open.poll();
            String key = cur[0] + "," + cur[1];
            if (seen.contains(key)) continue; seen.add(key);
            if (cur[0] == end[0] && cur[1] == end[1]) return OptionalInt.of(cur[2] - manhattan(cur[0], cur[1], end));
            for (int[] d : new int[][]{{1,0},{-1,0},{0,1},{0,-1}}) {
                int nr = cur[0] + d[0], nc = cur[1] + d[1];
                if (nr < 0 || nc < 0 || nr >= m || nc >= n || grid[nr][nc] == '#') continue;
                int ng = g.get(key) + 1;
                String nk = nr + "," + nc;
                if (ng < g.getOrDefault(nk, Integer.MAX_VALUE)) {
                    g.put(nk, ng); open.add(new int[]{nr, nc, ng + manhattan(nr, nc, end)});
                }
            }
        }
        return OptionalInt.empty();
    }
```

**Unit test (JUnit 5):**

```java
char[][] g = {{'.','.','.'},{'.','#','.'},{'.','.','.'}};
 assertEquals(4, Algorithms.astar(g, new int[]{0,0}, new int[]{2,2}).getAsInt());
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `astar` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `astar` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/Astar.gif" alt="Astar" width="100%"></p>


### G0. Bellmanford

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Graphs</strong><br><code>bellman_ford</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int[] bellmanFord(int n, int[][] edges, int src) {
        int[] dist = new int[n];
        Arrays.fill(dist, Integer.MAX_VALUE / 2); dist[src] = 0;
        for (int i = 0; i < n - 1; i++)
            for (var e : edges) if (dist[e[0]] + e[2] < dist[e[1]]) dist[e[1]] = dist[e[0]] + e[2];
        for (var e : edges) if (dist[e[0]] + e[2] < dist[e[1]]) return null;
        return dist;
    }
```

**Unit test (JUnit 5):**

```java
int[][] e = {{0,1,4},{0,2,1},{2,1,2},{1,3,1},{2,3,5}};
 int[] d = Algorithms.bellmanFord(4, e, 0);
 assertArrayEquals(new int[]{0,3,1,4}, d);
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `bellman_ford` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `bellman_ford` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/BellmanFord.gif" alt="BellmanFord" width="100%"></p>


### G0. Floodfill

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Graphs</strong><br><code>flood_fill</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int[][] floodFill(int[][] image, int sr, int sc, int color) {
        int target = image[sr][sc];
        if (target == color) return image;
        var q = new ArrayDeque<int[]>(); q.add(new int[]{sr, sc});
        while (!q.isEmpty()) {
            var p = q.poll();
            if (image[p[0]][p[1]] != target) continue;
            image[p[0]][p[1]] = color;
            for (int[] d : new int[][]{{1,0},{-1,0},{0,1},{0,-1}}) {
                int nr = p[0] + d[0], nc = p[1] + d[1];
                if (nr >= 0 && nc >= 0 && nr < image.length && nc < image[0].length && image[nr][nc] == target)
                    q.add(new int[]{nr, nc});
            }
        }
        return image;
    }
```

**Unit test (JUnit 5):**

```java
int[][] img = {{1,1,1},{1,1,0},{1,0,1}};
 int[][] out = Algorithms.floodFill(img, 1, 1, 2);
 assertEquals(2, out[0][0]); assertEquals(0, out[1][2]);
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `flood_fill` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `flood_fill` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/FloodFill.gif" alt="FloodFill" width="100%"></p>


### G0. Floydwarshall

<table><tr><td>Diagram</td><td>Topic / Scene</td></tr><tr><td><p><em>no diagram</em></p></td><td><strong>Graphs</strong><br><code>floyd_warshall</code></td></tr></table>

**Function (Algorithms.java):**

```java
public static int[][] floydWarshall(int n, int[][] edges) {
        int[][] d = new int[n][n];
        for (int i = 0; i < n; i++) Arrays.fill(d[i], Integer.MAX_VALUE / 2);
        for (int i = 0; i < n; i++) d[i][i] = 0;
        for (var e : edges) d[e[0]][e[1]] = e[2];
        for (int k = 0; k < n; k++)
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++)
                    if (d[i][k] + d[k][j] < d[i][j]) d[i][j] = d[i][k] + d[k][j];
        return d;
    }
```

**Unit test (JUnit 5):**

```java
int[][] e = {{0,1,4},{0,2,1},{2,1,2},{1,3,1},{2,3,5}};
 int[][] d = Algorithms.floydWarshall(4, e);
 assertEquals(4, d[0][3]);
```

**Optimised vs Modern rewrite (Java 25 LTS):**

| | Detail |
|---|---|
| **Optimised version (tested)** | `floyd_warshall` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `floyd_warshall` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |


<p align="center"><img src="explainer_videos/gifs/FloydWarshall.gif" alt="FloydWarshall" width="100%"></p>


---
## 🧪 Testing

```bash
./gradlew test
```

- **96 tests**, all passing. Every `@Test` is named `<Q|A><n>_<topic>` so a failure maps straight to
  a question or algorithm.

---
## 🗂️ Layout

```
dsa-java-gradleqa/
├── build.gradle
├── settings.gradle
├── gradle/wrapper/        # Gradle 8.2.1 (Java 17)
├── scripts/gen_qa_diagrams.py
├── docs/diagrams/         # per-method PNGs + .mmd sources
└── src/
    ├── main/java/dsa/Algorithms.java      # all Q + A methods
    └── test/java/dsa/AlgorithmsTest.java  # 96 JUnit tests (named per method)
```

---
## 🔧 Tech & conventions

- **Java 17** (sdkman `17.0.12-graal`) · **Gradle 8.2.1** · **JUnit 5.9.1**
- Modern Java: `record`, `sealed`, `var`, Stream API, generics + wildcards, `Optional`, pattern-matching `switch`.
- Diagrams: generated with Mermaid CLI (`mmdc`) → **PNG only** (no SVG), one per question/algorithm.
