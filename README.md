# DSA Java QA Harness — Visual Explainers


> Animated walkthroughs generated with the [manim-storytelling-skills](https://github.com/dbillion/manim-storytelling-skills) pack 
(HeyGen-inspired narrative to 5-act Manim walkthrough, closed with a "verified by test" beat). 
Each block: topic + diagram + question solved, then the real function beside the real JUnit test, then the full-width animation.

## Topics

- [Arrays_Subarrays](#arrays_subarrays)
- [Backtracking](#backtracking)
- [DynamicProgramming](#dynamicprogramming)
- [Graphs](#graphs)
- [Heap_PQ](#heap_pq)
- [LinkedLists](#linkedlists)
- [NumberTheory](#numbertheory)
- [Searching](#searching)
- [SegmentTree](#segmenttree)
- [Sorting](#sorting)
- [Spanning_Topo](#spanning_topo)
- [Stacks_Queues](#stacks_queues)
- [Strings](#strings)
- [Trees](#trees)
- [Tries](#tries)
- [TwoPointers](#twopointers)
- [UnionFind](#unionfind)


## Interview Questions


### Arrays_Subarrays


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Arrays_Subarrays</strong><br><code>q05_missing_number</code></td>
<td><img src="docs/diagrams/Q5_missingNumber.png" alt="diagram" width="220"></td>
<td>Q5 missingNumber</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int missingNumber(int[] nums) {
        int x = nums.length;
        for (int i = 0; i &lt; nums.length; i++) x ^= i ^ nums[i];
        return x;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(2, Algorithms.missingNumber(new int[]{3,0,1}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q05_MissingNumber.gif" alt="Q05_MissingNumber" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Arrays_Subarrays</strong><br><code>q1_max_sum_subarray</code></td>
<td><img src="docs/diagrams/Q1_maxSumSubarray.png" alt="diagram" width="220"></td>
<td>Q1 maxSumSubarray</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static SubarrayResult maxSumSubarray(int[] nums) {
        int bestSum = nums[0], currentSum = nums[0];
        int bestStart = 0, bestEnd = 0, currentStart = 0;
        for (int i = 1; i &lt; nums.length; i++) {
            if (currentSum &lt; 0) { currentSum = nums[i]; currentStart = i; }
            else currentSum += nums[i];
            if (currentSum &gt; bestSum) { bestSum = currentSum; bestStart = currentStart; bestEnd = i; }
        }
        return new SubarrayResult(bestSum, Arrays.copyOfRange(nums, bestStart, bestEnd + 1));
    }</code></pre></td><td colspan="2"><pre><code class="language-java">var r = Algorithms.maxSumSubarray(new int[]{-2,1,-3,4,-1,2,1,-5,4});
 assertEquals(6, r.sum());
 assertArrayEquals(new int[]{4,-1,2,1}, r.subarray());</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q01_MaxSumSubarray.gif" alt="Q01_MaxSumSubarray" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Arrays_Subarrays</strong><br><code>q4_kadane_via_prefix_sums</code></td>
<td><img src="docs/diagrams/Q4_kadaneViaPrefixSums.png" alt="diagram" width="220"></td>
<td>Q4 kadaneViaPrefixSums</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int kadaneViaPrefixSums(int[] nums) {
        int[] minPrefix = {0};   // running minimum of prefix sums (starts at 0 for empty prefix)
        int[] best = {nums[0]};
        int[] running = {0};     // running prefix sum
        for (int n : nums) {
            running[0] += n;
            best[0] = Math.max(best[0], running[0] - minPrefix[0]);
            minPrefix[0] = Math.min(minPrefix[0], running[0]);
        }
        return best[0];
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(6, Algorithms.kadaneViaPrefixSums(new int[]{-2,1,-3,4,-1,2,1,-5,4}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q04_KadaneViaPrefixSums.gif" alt="Q04_KadaneViaPrefixSums" width="100%"></td></tr>
</table>


### DynamicProgramming


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>DynamicProgramming</strong><br><code>q32_climb_stairs</code></td>
<td><img src="docs/diagrams/Q32_climbStairs.png" alt="diagram" width="220"></td>
<td>Q32 climbStairs</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int climbStairs(int n) {
        if (n &lt; 3) return n;
        int a = 1, b = 2;
        for (int i = 3; i &lt;= n; i++) { int t = a + b; a = b; b = t; }
        return b;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(3, Algorithms.climbStairs(3));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q32_ClimbStairs.gif" alt="Q32_ClimbStairs" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>DynamicProgramming</strong><br><code>q33_coin_change</code></td>
<td><img src="docs/diagrams/Q33_coinChange.png" alt="diagram" width="220"></td>
<td>Q33 coinChange</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int coinChange(int[] coins, int amount) {
        int[] dp = new int[amount + 1]; Arrays.fill(dp, amount + 1); dp[0] = 0;
        for (int a = 1; a &lt;= amount; a++)
            for (int c : coins) if (c &lt;= a) dp[a] = Math.min(dp[a], dp[a - c] + 1);
        return dp[amount] &gt; amount ? -1 : dp[amount];
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(3, Algorithms.coinChange(new int[]{1,2,5}, 11));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q33_CoinChange.gif" alt="Q33_CoinChange" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>DynamicProgramming</strong><br><code>q35_edit_distance</code></td>
<td><img src="docs/diagrams/Q35_editDistance.png" alt="diagram" width="220"></td>
<td>Q35 editDistance</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int editDistance(String a, String b) {
        int[][] dp = new int[a.length() + 1][b.length() + 1];
        for (int i = 0; i &lt;= a.length(); i++) dp[i][0] = i;
        for (int j = 0; j &lt;= b.length(); j++) dp[0][j] = j;
        for (int i = 1; i &lt;= a.length(); i++)
            for (int j = 1; j &lt;= b.length(); j++)
                dp[i][j] = Math.min(Math.min(dp[i-1][j] + 1, dp[i][j-1] + 1),
                        dp[i-1][j-1] + (a.charAt(i-1) == b.charAt(j-1) ? 0 : 1));
        return dp[a.length()][b.length()];
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(3, Algorithms.editDistance(&quot;horse&quot;, &quot;ros&quot;));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q35_EditDistance.gif" alt="Q35_EditDistance" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>DynamicProgramming</strong><br><code>q36_knapsack</code></td>
<td><img src="docs/diagrams/Q36_knapsack.png" alt="diagram" width="220"></td>
<td>Q36 knapsack</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static KnapsackResult knapsack(int[] weights, int[] values, int capacity) {
        int n = values.length;
        int[][] dp = new int[n + 1][capacity + 1];
        for (int i = 1; i &lt;= n; i++)
            for (int w = 0; w &lt;= capacity; w++)
                dp[i][w] = w &gt;= weights[i-1]
                        ? Math.max(dp[i-1][w], dp[i-1][w-weights[i-1]] + values[i-1]) : dp[i-1][w];
        int w = capacity; var items = new ArrayList&lt;Integer&gt;();
        for (int i = n; i &gt; 0 &amp;&amp; dp[i][w] &gt; 0; i--)
            if (dp[i][w] != dp[i-1][w]) { items.add(i-1); w -= weights[i-1]; }
        Collections.reverse(items);
        return new KnapsackResult(dp[n][capacity], items);
    }</code></pre></td><td colspan="2"><pre><code class="language-java">var r = Algorithms.knapsack(new int[]{1,3,4,5}, new int[]{1,4,5,7}, 7);
 assertEquals(9, r.value());</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q36_Knapsack.gif" alt="Q36_Knapsack" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>DynamicProgramming</strong><br><code>q40_count_inversions</code></td>
<td><img src="docs/diagrams/Q40_countInversions.png" alt="diagram" width="220"></td>
<td>Q40 countInversions</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int countInversions(int[] a) {
        return mergeSortCount(a, 0, a.length - 1, new int[a.length]);
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(3, Algorithms.countInversions(new int[]{2,4,1,3,5}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q40_CountInversions.gif" alt="Q40_CountInversions" width="100%"></td></tr>
</table>


### Graphs


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Graphs</strong><br><code>q27_clone_graph</code></td>
<td><img src="docs/diagrams/Q27_cloneGraph.png" alt="diagram" width="220"></td>
<td>Q27 cloneGraph</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class GraphNode {
        int val; List&lt;GraphNode&gt; neighbors = new ArrayList&lt;&gt;();
        GraphNode(int v) { this.val = v; }</code></pre></td><td colspan="2"><pre><code class="language-java">var n0 = new Algorithms.GraphNode(0);
 var n1 = new Algorithms.GraphNode(1);
 n0.neighbors.add(n1); n1.neighbors.add(n0);
 var clone = Algorithms.cloneGraph(n0);
 assertNotSame(n0, clone);
 assertEquals(1, clone.neighbors.size());
 assertEquals(0, clone.neighbors.get(0).neighbors.get(0).val); // points back to clone(0)</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q27_CloneGraph.gif" alt="Q27_CloneGraph" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Graphs</strong><br><code>q28_can_finish</code></td>
<td><img src="docs/diagrams/Q28_canFinish.png" alt="diagram" width="220"></td>
<td>Q28 canFinish</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static boolean canFinish(int numCourses, int[][] prerequisites) {
        var adj = new ArrayList&lt;List&lt;Integer&gt;&gt;();
        for (int i = 0; i &lt; numCourses; i++) adj.add(new ArrayList&lt;&gt;());
        int[] indeg = new int[numCourses];
        for (var p : prerequisites) { adj.get(p[1]).add(p[0]); indeg[p[0]]++; }
        var q = IntStream.range(0, numCourses).filter(i -&gt; indeg[i] == 0).boxed().collect(Collectors.toCollection(ArrayDeque::new));
        int visited = 0;
        while (!q.isEmpty()) {
            int u = q.poll(); visited++;
            for (int v : adj.get(u)) if (--indeg[v] == 0) q.add(v);
        }
        return visited == numCourses;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertTrue(Algorithms.canFinish(2, new int[][]{{1,0}}));
 assertFalse(Algorithms.canFinish(2, new int[][]{{1,0},{0,1}}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q28_CanFinish.gif" alt="Q28_CanFinish" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Graphs</strong><br><code>q30_shortest_path</code></td>
<td><img src="docs/diagrams/Q30_shortestPath.png" alt="diagram" width="220"></td>
<td>Q30 shortestPath</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static OptionalInt shortestPath(char[][] grid, int[] start, int[] end) {
        if (grid[start[0]][start[1]] == &#x27;#&#x27; || grid[end[0]][end[1]] == &#x27;#&#x27;) return OptionalInt.empty();
        var q = new ArrayDeque&lt;int[]&gt;(); q.add(new int[]{start[0], start[1], 0});
        var seen = new HashSet&lt;String&gt;(); seen.add(start[0] + &quot;,&quot; + start[1]);
        while (!q.isEmpty()) {
            var cur = q.poll();
            if (cur[0] == end[0] &amp;&amp; cur[1] == end[1]) return OptionalInt.of(cur[2]);
            for (int[] d : new int[][]{{1,0},{-1,0},{0,1},{0,-1}}) {
                int nr = cur[0] + d[0], nc = cur[1] + d[1];
                String key = nr + &quot;,&quot; + nc;
                if (nr &gt;= 0 &amp;&amp; nc &gt;= 0 &amp;&amp; nr &lt; grid.length &amp;&amp; nc &lt; grid[0].length
                        &amp;&amp; grid[nr][nc] != &#x27;#&#x27; &amp;&amp; seen.add(key))
                    q.add(new int[]{nr, nc, cur[2] + 1});
            }
        }
        return OptionalInt.empty();
    }</code></pre></td><td colspan="2"><pre><code class="language-java">char[][] g = {{&#x27;.&#x27;,&#x27;.&#x27;,&#x27;.&#x27;},{&#x27;.&#x27;,&#x27;#&#x27;,&#x27;.&#x27;},{&#x27;.&#x27;,&#x27;.&#x27;,&#x27;.&#x27;}};
 assertEquals(4, Algorithms.shortestPath(g, new int[]{0,0}, new int[]{2,2}).getAsInt());</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q30_ShortestPath.gif" alt="Q30_ShortestPath" width="100%"></td></tr>
</table>


### Heap_PQ


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Heap_PQ</strong><br><code>q18_median_of_sorted</code></td>
<td><img src="docs/diagrams/Q18_medianOfSorted.png" alt="diagram" width="220"></td>
<td>Q18 medianOfSorted</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static OptionalDouble medianOfSorted(int[] a, int[] b) {
        if (a.length == 0 &amp;&amp; b.length == 0) return OptionalDouble.empty();
        var merged = IntStream.concat(IntStream.of(a), IntStream.of(b)).sorted().toArray();
        int n = merged.length;
        return OptionalDouble.of(n % 2 == 1 ? merged[n / 2]
                : (merged[n / 2 - 1] + merged[n / 2]) / 2.0);
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(2.0, Algorithms.medianOfSorted(new int[]{1,3}, new int[]{2}).getAsDouble());</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q18_MedianOfSorted.gif" alt="Q18_MedianOfSorted" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Heap_PQ</strong><br><code>q39_kth_smallest</code></td>
<td>—</td>
<td>Q39 kthSmallEst</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int kthSmallest(int[] a, int k) {
        var list = Arrays.stream(a).boxed().collect(Collectors.toList());
        return quickselect(list, k - 1);
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(7, Algorithms.kthSmallest(new int[]{7,10,4,3,20,15}, 3));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q39_KthSmallest.gif" alt="Q39_KthSmallest" width="100%"></td></tr>
</table>


### LinkedLists


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>LinkedLists</strong><br><code>q20_has_cycle</code></td>
<td><img src="docs/diagrams/Q20_hasCycle.png" alt="diagram" width="220"></td>
<td>Q20 hasCycle</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class ListNode {
        int val; ListNode next;
        ListNode(int v) { this.val = v; }</code></pre></td><td colspan="2"><pre><code class="language-java">var a = new Algorithms.ListNode(1); a.next = new Algorithms.ListNode(2); a.next.next = a;
 assertTrue(Algorithms.hasCycle(a));
 var b = new Algorithms.ListNode(1); b.next = new Algorithms.ListNode(2);
 assertFalse(Algorithms.hasCycle(b));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q20_HasCycle.gif" alt="Q20_HasCycle" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>LinkedLists</strong><br><code>q20_queue_with_stacks</code></td>
<td><img src="docs/diagrams/Q20_queueWithStacks.png" alt="diagram" width="220"></td>
<td>Q20 queueWithStacks</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><em>(source not extracted — see Algorithms.java)</em></td><td colspan="2"><pre><code class="language-java">var q = new Algorithms.QueueWithStacks(); q.enqueue(1); q.enqueue(2);
 assertEquals(1, q.dequeue()); assertEquals(2, q.dequeue());</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q20_QueueWithStacks.gif" alt="Q20_QueueWithStacks" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>LinkedLists</strong><br><code>q21_merge_two_lists</code></td>
<td><img src="docs/diagrams/Q21_mergeTwoLists.png" alt="diagram" width="220"></td>
<td>Q21 mergeTwoLists</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class ListNode {
        int val; ListNode next;
        ListNode(int v) { this.val = v; }</code></pre></td><td colspan="2"><pre><code class="language-java">var x = new Algorithms.ListNode(1); x.next = new Algorithms.ListNode(3);
 var y = new Algorithms.ListNode(2); y.next = new Algorithms.ListNode(4);
 var m = Algorithms.mergeTwoLists(x, y);
 assertEquals(1, m.val); assertEquals(2, m.next.val); assertEquals(3, m.next.next.val);</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q21_MergeTwoLists.gif" alt="Q21_MergeTwoLists" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>LinkedLists</strong><br><code>q22_remove_nth_from_end</code></td>
<td><img src="docs/diagrams/Q22_removeNthFromEnd.png" alt="diagram" width="220"></td>
<td>Q22 removeNthFromEnd</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class ListNode {
        int val; ListNode next;
        ListNode(int v) { this.val = v; }</code></pre></td><td colspan="2"><pre><code class="language-java">var h = new Algorithms.ListNode(1); h.next = new Algorithms.ListNode(2); h.next.next = new Algorithms.ListNode(3);
 var r = Algorithms.removeNthFromEnd(h, 2);
 assertEquals(1, r.val); assertEquals(3, r.next.val);</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q22_RemoveNthFromEnd.gif" alt="Q22_RemoveNthFromEnd" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>LinkedLists</strong><br><code>q34_lis</code></td>
<td><img src="docs/diagrams/Q21_mergeTwoLists.png" alt="diagram" width="220"></td>
<td>Q34 lengthOfLIS</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int lengthOfLIS(int[] nums) {
        int[] dp = new int[nums.length];
        int len = 0;
        for (int x : nums) {
            int i = Arrays.binarySearch(dp, 0, len, x);
            if (i &lt; 0) i = -(i + 1);
            dp[i] = x;
            if (i == len) len++;
        }
        return len;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(4, Algorithms.lengthOfLIS(new int[]{10,9,2,5,3,7,101,18}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q21_MergeTwoLists.gif" alt="Q21_MergeTwoLists" width="100%"></td></tr>
</table>


### Searching


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Searching</strong><br><code>q16_search_rotated</code></td>
<td><img src="docs/diagrams/Q16_searchRotated.png" alt="diagram" width="220"></td>
<td>Q16 searchRotated</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int searchRotated(int[] nums, int target) {
        int l = 0, r = nums.length - 1;
        while (l &lt;= r) {
            int m = l + (r - l) / 2;
            if (nums[m] == target) return m;
            if (nums[l] &lt;= nums[m]) {
                if (target &gt;= nums[l] &amp;&amp; target &lt; nums[m]) r = m - 1; else l = m + 1;
            } else {
                if (target &gt; nums[m] &amp;&amp; target &lt;= nums[r]) l = m + 1; else r = m - 1;
            }
        }
        return -1;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(4, Algorithms.searchRotated(new int[]{4,5,6,7,0,1,2}, 0));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q16_SearchRotated.gif" alt="Q16_SearchRotated" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Searching</strong><br><code>q17_first_bad_version</code></td>
<td><img src="docs/diagrams/Q17_firstBadVersion.png" alt="diagram" width="220"></td>
<td>Q17 firstBadVersion</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int firstBadVersion(int n, IntPredicate isBad) {
        int l = 1, r = n;
        while (l &lt; r) {
            int m = l + (r - l) / 2;
            if (isBad.test(m)) r = m; else l = m + 1;
        }
        return l;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(4, Algorithms.firstBadVersion(5, v -&gt; v &gt;= 4));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q17_FirstBadVersion.gif" alt="Q17_FirstBadVersion" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Searching</strong><br><code>q38_interpolation_search</code></td>
<td><img src="docs/diagrams/Q38_interpolationSearch.png" alt="diagram" width="220"></td>
<td>Q38 interpolationSearch</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int interpolationSearch(int[] a, int key) {
        int lo = 0, hi = a.length - 1;
        while (lo &lt;= hi &amp;&amp; key &gt;= a[lo] &amp;&amp; key &lt;= a[hi]) {
            if (lo == hi) return a[lo] == key ? lo : -1;
            int pos = lo + (key - a[lo]) * (hi - lo) / (a[hi] - a[lo]);
            if (a[pos] == key) return pos;
            if (a[pos] &lt; key) lo = pos + 1; else hi = pos - 1;
        }
        return -1;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">int[] a = {10,20,30,40,50};
 assertEquals(2, Algorithms.interpolationSearch(a, 30));
 assertEquals(-1, Algorithms.interpolationSearch(a, 35));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q38_InterpolationSearch.gif" alt="Q38_InterpolationSearch" width="100%"></td></tr>
</table>


### Stacks_Queues


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Stacks_Queues</strong><br><code>q16_array_stack</code></td>
<td><img src="docs/diagrams/Q16_arrayStack.png" alt="diagram" width="220"></td>
<td>Q16 arrayStack</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class ArrayStack {
        private final int[] a; private int top = 0;
        public ArrayStack(int cap) { a = new int[cap]; }</code></pre></td><td colspan="2"><pre><code class="language-java">var s = new Algorithms.ArrayStack(3); s.push(1); s.push(2);
 assertEquals(2, s.top()); assertEquals(2, s.pop()); assertEquals(1, s.pop());</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q16_ArrayStack.gif" alt="Q16_ArrayStack" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Stacks_Queues</strong><br><code>q17_min_stack</code></td>
<td><img src="docs/diagrams/Q17_minStack.png" alt="diagram" width="220"></td>
<td>Q17 minStack</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><em>(source not extracted — see Algorithms.java)</em></td><td colspan="2"><pre><code class="language-java">var s = new Algorithms.MinStack(); s.push(3); s.push(1); s.push(2);
 assertEquals(1, s.getMin()); s.pop(); assertEquals(1, s.getMin());</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q17_MinStack.gif" alt="Q17_MinStack" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Stacks_Queues</strong><br><code>q18_circular_queue</code></td>
<td><img src="docs/diagrams/Q18_circularQueue.png" alt="diagram" width="220"></td>
<td>Q18 circularQueue</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class CircularQueue {
        private final int[] buf; private int head = 0, tail = 0, size = 0;
        public CircularQueue(int cap) { buf = new int[cap]; }</code></pre></td><td colspan="2"><pre><code class="language-java">var q = new Algorithms.CircularQueue(3);
 assertTrue(q.enqueue(1)); assertTrue(q.enqueue(2)); assertEquals(1, q.dequeue());
 assertEquals(2, q.dequeue()); assertTrue(q.isEmpty());</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q18_CircularQueue.gif" alt="Q18_CircularQueue" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Stacks_Queues</strong><br><code>q19_max_stack</code></td>
<td><img src="docs/diagrams/Q19_maxStack.png" alt="diagram" width="220"></td>
<td>Q19 maxStack</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><em>(source not extracted — see Algorithms.java)</em></td><td colspan="2"><pre><code class="language-java">var s = new Algorithms.MaxStack(); s.push(1); s.push(3); s.push(2);
 assertEquals(3, s.getMax()); s.pop(); assertEquals(3, s.top()); assertEquals(3, s.getMax());</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q19_MaxStack.gif" alt="Q19_MaxStack" width="100%"></td></tr>
</table>


### Strings


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Strings</strong><br><code>q10_longest_substring</code></td>
<td>—</td>
<td>Q10 lengthOfLongestSubstring</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int lengthOfLongestSubstring(String s) {
        var seen = new HashSet&lt;Character&gt;();
        int left = 0, best = 0;
        for (int right = 0; right &lt; s.length(); right++) {
            while (seen.contains(s.charAt(right))) seen.remove(s.charAt(left++));
            seen.add(s.charAt(right));
            best = Math.max(best, right - left + 1);
        }
        return best;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(3, Algorithms.lengthOfLongestSubstring(&quot;abcabcbb&quot;));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q10_LongestSubstring.gif" alt="Q10_LongestSubstring" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Strings</strong><br><code>q11_is_palindrome</code></td>
<td><img src="docs/diagrams/Q11_isPalindrome.png" alt="diagram" width="220"></td>
<td>Q11 isPalindrome</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static boolean isPalindrome(String s) {
        String cleaned = s.replaceAll(&quot;[^a-zA-Z0-9]&quot;, &quot;&quot;).toLowerCase();
        return IntStream.range(0, cleaned.length() / 2)
                .allMatch(i -&gt; cleaned.charAt(i) == cleaned.charAt(cleaned.length() - 1 - i));
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertTrue(Algorithms.isPalindrome(&quot;A man, a plan, a canal: Panama&quot;));
 assertFalse(Algorithms.isPalindrome(&quot;race a car&quot;));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q11_IsPalindrome.gif" alt="Q11_IsPalindrome" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Strings</strong><br><code>q12_longest_common_prefix</code></td>
<td><img src="docs/diagrams/Q12_longestCommonPrefix.png" alt="diagram" width="220"></td>
<td>Q12 longestCommonPrefix</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static String longestCommonPrefix(String[] strs) {
        if (strs.length == 0) return &quot;&quot;;
        String prefix = strs[0];
        for (String s : strs) {
            while (!s.startsWith(prefix)) prefix = prefix.substring(0, prefix.length() - 1);
        }
        return prefix;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(&quot;fl&quot;, Algorithms.longestCommonPrefix(new String[]{&quot;flower&quot;,&quot;flow&quot;,&quot;flight&quot;}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q12_LongestCommonPrefix.gif" alt="Q12_LongestCommonPrefix" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Strings</strong><br><code>q14_run_length_encode</code></td>
<td><img src="docs/diagrams/Q14_runLengthEncode.png" alt="diagram" width="220"></td>
<td>Q14 runLengthEncode</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static RLE runLengthEncode(String s) {
        if (s.isEmpty()) return new RLE(&quot;&quot;);
        var sb = new StringBuilder();
        int count = 1;
        for (int i = 1; i &lt;= s.length(); i++) {
            if (i &lt; s.length() &amp;&amp; s.charAt(i) == s.charAt(i - 1)) count++;
            else { sb.append(s.charAt(i - 1)).append(count); count = 1; }
        }
        return new RLE(sb.toString());
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(&quot;a3b2c1&quot;, Algorithms.runLengthEncode(&quot;aaabbc&quot;).encoded());</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q14_RunLengthEncode.gif" alt="Q14_RunLengthEncode" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Strings</strong><br><code>q2_all_palindromic_substrings</code></td>
<td><img src="docs/diagrams/Q2_allPalindromicSubstrings.png" alt="diagram" width="220"></td>
<td>Q2 allPalindromicSubstrings</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static List&lt;String&gt; allPalindromicSubstrings(String s) {
        List&lt;String&gt; result = new ArrayList&lt;&gt;();
        for (int center = 0; center &lt; 2 * s.length() - 1; center++) {
            int left = center / 2, right = left + center % 2;
            while (left &gt;= 0 &amp;&amp; right &lt; s.length() &amp;&amp; s.charAt(left) == s.charAt(right)) {
                result.add(s.substring(left, right + 1));
                left--; right++;
            }
        }
        return result;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">var pals = Algorithms.allPalindromicSubstrings(&quot;abcba&quot;);
 assertEquals(7, pals.size());
 assertTrue(pals.containsAll(List.of(&quot;a&quot;,&quot;b&quot;,&quot;c&quot;,&quot;bcb&quot;,&quot;abcba&quot;)));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q02_AllPalindromicSubstrings.gif" alt="Q02_AllPalindromicSubstrings" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Strings</strong><br><code>q6_group_anagrams</code></td>
<td><img src="docs/diagrams/Q6_groupAnagrams.png" alt="diagram" width="220"></td>
<td>Q6 groupAnagrams</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static List&lt;List&lt;String&gt;&gt; groupAnagrams(String[] words) {
        return new ArrayList&lt;&gt;(Arrays.stream(words)
                .collect(Collectors.groupingBy(w -&gt; w.chars().sorted()
                        .collect(StringBuilder::new, (sb, c) -&gt; sb.append((char) c), StringBuilder::append).toString()))
                .values());
    }</code></pre></td><td colspan="2"><pre><code class="language-java">var groups = Algorithms.groupAnagrams(new String[]{&quot;eat&quot;,&quot;tea&quot;,&quot;tan&quot;,&quot;ate&quot;,&quot;nat&quot;,&quot;bat&quot;});
 assertEquals(3, groups.size());</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q06_GroupAnagrams.gif" alt="Q06_GroupAnagrams" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Strings</strong><br><code>q6_merge_two_sorted</code></td>
<td><img src="docs/diagrams/Q6_mergeTwoSorted.png" alt="diagram" width="220"></td>
<td>Q6 mergeTwoSorted</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int[] mergeTwoSorted(int[] a, int[] b) {
        int[] out = new int[a.length + b.length]; int i = 0, j = 0, k = 0;
        while (i &lt; a.length &amp;&amp; j &lt; b.length) out[k++] = a[i] &lt;= b[j] ? a[i++] : b[j++];
        while (i &lt; a.length) out[k++] = a[i++];
        while (j &lt; b.length) out[k++] = b[j++];
        return out;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertArrayEquals(new int[]{1,2,3,4,5,6}, Algorithms.mergeTwoSorted(new int[]{1,3,5}, new int[]{2,4,6}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q06_MergeTwoSorted.gif" alt="Q06_MergeTwoSorted" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Strings</strong><br><code>q8_first_unique_char</code></td>
<td><img src="docs/diagrams/Q8_firstUniqueChar.png" alt="diagram" width="220"></td>
<td>Q8 firstUniqueChar</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static OptionalInt firstUniqueChar(String s) {
        var counts = s.chars().boxed()
                .collect(Collectors.groupingBy(c -&gt; c, Collectors.counting()));
        for (int i = 0; i &lt; s.length(); i++) {
            if (counts.get((int) s.charAt(i)) == 1L) return OptionalInt.of(i);
        }
        return OptionalInt.empty();
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(0, Algorithms.firstUniqueChar(&quot;leetcode&quot;).getAsInt());
 assertTrue(Algorithms.firstUniqueChar(&quot;aabb&quot;).isEmpty());</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q08_FirstUniqueChar.gif" alt="Q08_FirstUniqueChar" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Strings</strong><br><code>q9_remove_duplicates</code></td>
<td><img src="docs/diagrams/Q9_removeDuplicates.png" alt="diagram" width="220"></td>
<td>Q9 removeDuplicates</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int removeDuplicates(int[] nums) {
        if (nums.length == 0) return 0;
        int k = 1;
        for (int i = 1; i &lt; nums.length; i++) if (nums[i] != nums[k - 1]) nums[k++] = nums[i];
        return k;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">int[] a = {1,1,2,2,3}; assertEquals(3, Algorithms.removeDuplicates(a));
 assertArrayEquals(new int[]{1,2,3,2,3}, a);</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q09_RemoveDuplicates.gif" alt="Q09_RemoveDuplicates" width="100%"></td></tr>
</table>


### Trees


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Trees</strong><br><code>q22_lca</code></td>
<td><img src="docs/diagrams/Q22_lca.png" alt="diagram" width="220"></td>
<td>Q22 lca</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class TreeNode {
        int val; TreeNode left, right;
        TreeNode(int v) { this.val = v; }</code></pre></td><td colspan="2"><pre><code class="language-java">Algorithms.TreeNode r = new Algorithms.TreeNode(1);
 r.left = new Algorithms.TreeNode(2); r.right = new Algorithms.TreeNode(3);
 r.left.left = new Algorithms.TreeNode(4); r.left.right = new Algorithms.TreeNode(5);
 assertEquals(2, Algorithms.lowestCommonAncestor(r, r.left.left, r.left.right).val);</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q22_Lca.gif" alt="Q22_Lca" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Trees</strong><br><code>q23_is_valid_b_s_t</code></td>
<td><img src="docs/diagrams/Q23_isValidBST.png" alt="diagram" width="220"></td>
<td>Q23 isValidBST</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class TreeNode {
        int val; TreeNode left, right;
        TreeNode(int v) { this.val = v; }</code></pre></td><td colspan="2"><pre><code class="language-java">Algorithms.TreeNode r = new Algorithms.TreeNode(2);
 r.left = new Algorithms.TreeNode(1); r.right = new Algorithms.TreeNode(3);
 assertTrue(Algorithms.isValidBST(r));
 Algorithms.TreeNode bad = new Algorithms.TreeNode(5);
 bad.left = new Algorithms.TreeNode(6); bad.right = new Algorithms.TreeNode(7);
 assertFalse(Algorithms.isValidBST(bad));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q23_IsValidBST.gif" alt="Q23_IsValidBST" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Trees</strong><br><code>q24_inorder</code></td>
<td><img src="docs/diagrams/Q24_inorder.png" alt="diagram" width="220"></td>
<td>Q24 inorder</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class TreeNode {
        int val; TreeNode left, right;
        TreeNode(int v) { this.val = v; }</code></pre></td><td colspan="2"><pre><code class="language-java">Algorithms.TreeNode root = new Algorithms.TreeNode(2);
 root.left = new Algorithms.TreeNode(1); root.right = new Algorithms.TreeNode(3);
 assertEquals(List.of(1,2,3), Algorithms.inorder(root));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q24_Inorder.gif" alt="Q24_Inorder" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Trees</strong><br><code>q24_serialize_tree</code></td>
<td><img src="docs/diagrams/Q24_serializeTree.png" alt="diagram" width="220"></td>
<td>Q24 serializeTree</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class TreeNode {
        int val; TreeNode left, right;
        TreeNode(int v) { this.val = v; }</code></pre></td><td colspan="2"><pre><code class="language-java">Algorithms.TreeNode r = new Algorithms.TreeNode(1);
 r.left = new Algorithms.TreeNode(2); r.right = new Algorithms.TreeNode(3);
 assertEquals(List.of(1,2,3), Algorithms.serializeTree(r));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q24_SerializeTree.gif" alt="Q24_SerializeTree" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Trees</strong><br><code>q25_is_same_tree</code></td>
<td><img src="docs/diagrams/Q25_isSameTree.png" alt="diagram" width="220"></td>
<td>Q25 isSameTree</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class TreeNode {
        int val; TreeNode left, right;
        TreeNode(int v) { this.val = v; }</code></pre></td><td colspan="2"><pre><code class="language-java">Algorithms.TreeNode a = new Algorithms.TreeNode(1); a.left = new Algorithms.TreeNode(2);
 Algorithms.TreeNode b = new Algorithms.TreeNode(1); b.left = new Algorithms.TreeNode(2);
 assertTrue(Algorithms.isSameTree(a, b));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q25_IsSameTree.gif" alt="Q25_IsSameTree" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Trees</strong><br><code>q26_diameter</code></td>
<td><img src="docs/diagrams/Q26_diameter.png" alt="diagram" width="220"></td>
<td>Q26 diameter</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class TreeNode {
        int val; TreeNode left, right;
        TreeNode(int v) { this.val = v; }</code></pre></td><td colspan="2"><pre><code class="language-java">Algorithms.TreeNode r = new Algorithms.TreeNode(1);
 r.left = new Algorithms.TreeNode(2); r.left.left = new Algorithms.TreeNode(4);
 r.right = new Algorithms.TreeNode(3); r.right.right = new Algorithms.TreeNode(5);
 assertEquals(4, Algorithms.diameter(r)); // 4-&gt;2-&gt;1-&gt;3-&gt;5 path length 4</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q26_Diameter.gif" alt="Q26_Diameter" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Trees</strong><br><code>q27_mirror</code></td>
<td><img src="docs/diagrams/Q27_mirror.png" alt="diagram" width="220"></td>
<td>Q27 mirror</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class TreeNode {
        int val; TreeNode left, right;
        TreeNode(int v) { this.val = v; }</code></pre></td><td colspan="2"><pre><code class="language-java">Algorithms.TreeNode r = new Algorithms.TreeNode(1);
 r.left = new Algorithms.TreeNode(2); r.right = new Algorithms.TreeNode(3);
 Algorithms.mirror(r);
 assertEquals(3, r.left.val); assertEquals(2, r.right.val);</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q27_Mirror.gif" alt="Q27_Mirror" width="100%"></td></tr>
</table>


### TwoPointers


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>TwoPointers</strong><br><code>q03_two_sum</code></td>
<td><img src="docs/diagrams/Q3_twoSum.png" alt="diagram" width="220"></td>
<td>Q3 twoSum</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int[] twoSum(int[] nums, int target) {
        var seen = new HashMap&lt;Integer, Integer&gt;();
        for (int i = 0; i &lt; nums.length; i++) {
            int complement = target - nums[i];
            if (seen.containsKey(complement)) return new int[]{seen.get(complement), i};
            seen.put(nums[i], i);
        }
        throw new NoSuchElementException(&quot;no two sum solution&quot;);
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertArrayEquals(new int[]{0,1}, Algorithms.twoSum(new int[]{2,7,11,15}, 9));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q03_TwoSum.gif" alt="Q03_TwoSum" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>TwoPointers</strong><br><code>q09_three_sum</code></td>
<td><img src="docs/diagrams/Q9_threeSum.png" alt="diagram" width="220"></td>
<td>Q9 threeSum</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static List&lt;List&lt;Integer&gt;&gt; threeSum(int[] nums) {
        Arrays.sort(nums);
        var result = new ArrayList&lt;List&lt;Integer&gt;&gt;();
        for (int i = 0; i &lt; nums.length - 2; i++) {
            if (i &gt; 0 &amp;&amp; nums[i] == nums[i - 1]) continue;
            int l = i + 1, r = nums.length - 1;
            while (l &lt; r) {
                int sum = nums[i] + nums[l] + nums[r];
                if (sum == 0) {
                    result.add(List.of(nums[i], nums[l], nums[r]));
                    while (l &lt; r &amp;&amp; nums[l] == nums[l + 1]) l++;
                    while (l &lt; r &amp;&amp; nums[r] == nums[r - 1]) r--;
                    l++; r--;
                } else if (sum &lt; 0) l++; else r--;
            }
        }
        return result;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(List.of(List.of(-1,-1,2), List.of(-1,0,1)),
 Algorithms.threeSum(new int[]{-1,0,1,2,-1,-4}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q09_ThreeSum.gif" alt="Q09_ThreeSum" width="100%"></td></tr>
</table>


### Misc


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Other</strong><br><code>q07_max_area</code></td>
<td><img src="docs/diagrams/Q7_maxArea.png" alt="diagram" width="220"></td>
<td>Q7 maxArea</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int maxArea(int[] heights) {
        int left = 0, right = heights.length - 1, best = 0;
        while (left &lt; right) {
            int area = Math.min(heights[left], heights[right]) * (right - left);
            best = Math.max(best, area);
            if (heights[left] &lt; heights[right]) left++; else right--;
        }
        return best;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(49, Algorithms.maxArea(new int[]{1,8,6,2,5,4,8,3,7}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Q07_MaxArea.gif" alt="Q07_MaxArea" width="100%"></td></tr>
</table>


## Algorithms


### Arrays_Subarrays


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Arrays_Subarrays</strong><br><code>a11_sliding_window_max</code></td>
<td><img src="docs/diagrams/A11_slidingWindowMax.png" alt="diagram" width="220"></td>
<td>A11 slidingWindowMax</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int[] slidingWindowMax(int[] a, int k) {
        if (a.length == 0) return new int[0];
        var dq = new ArrayDeque&lt;Integer&gt;();
        int[] out = new int[a.length - k + 1];
        for (int i = 0; i &lt; a.length; i++) {
            while (!dq.isEmpty() &amp;&amp; dq.peekFirst() &lt; i - k + 1) dq.pollFirst();
            while (!dq.isEmpty() &amp;&amp; a[dq.peekLast()] &lt;= a[i]) dq.pollLast();
            dq.addLast(i);
            if (i &gt;= k - 1) out[i - k + 1] = a[dq.peekFirst()];
        }
        return out;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertArrayEquals(new int[]{3,3,5,5,6,7}, Algorithms.slidingWindowMax(new int[]{1,3,-1,-3,5,3,6,7}, 3));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A11_SlidingWindowMax.gif" alt="A11_SlidingWindowMax" width="100%"></td></tr>
</table>


### Backtracking


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Backtracking</strong><br><code>a28_subsets</code></td>
<td><img src="docs/diagrams/A28_subsets.png" alt="diagram" width="220"></td>
<td>A28 subsets</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static List&lt;List&lt;Integer&gt;&gt; subsets(int[] nums) {
        var res = new ArrayList&lt;List&lt;Integer&gt;&gt;(); var cur = new ArrayList&lt;Integer&gt;();
        backtrackSubsets(nums, 0, cur, res);
        return res;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">var s = Algorithms.subsets(new int[]{1,2});
 assertEquals(4, s.size());
 assertTrue(s.contains(List.of())); assertTrue(s.contains(List.of(1,2)));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A28_Subsets.gif" alt="A28_Subsets" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Backtracking</strong><br><code>a29_permutations</code></td>
<td><img src="docs/diagrams/A29_permutations.png" alt="diagram" width="220"></td>
<td>A29 permutations</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static List&lt;List&lt;Integer&gt;&gt; permutations(int[] nums) {
        var res = new ArrayList&lt;List&lt;Integer&gt;&gt;();
        var used = new boolean[nums.length];
        backtrackPerm(nums, new ArrayList&lt;&gt;(), used, res);
        return res;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(6, Algorithms.permutations(new int[]{1,2,3}).size());</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A29_Permutations.gif" alt="A29_Permutations" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Backtracking</strong><br><code>a30_n_queens</code></td>
<td><img src="docs/diagrams/A30_nQueens.png" alt="diagram" width="220"></td>
<td>A30 nQueens</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int nQueens(int n) {
        int[] cols = new int[n]; int[] count = {0};
        placeQueens(n, 0, cols, new boolean[n], new boolean[2 * n], new boolean[2 * n], count);
        return count[0];
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(2, Algorithms.nQueens(4));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A30_NQueens.gif" alt="A30_NQueens" width="100%"></td></tr>
</table>


### DynamicProgramming


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>DynamicProgramming</strong><br><code>a15_lcs</code></td>
<td><img src="docs/diagrams/A15_lcs.png" alt="diagram" width="220"></td>
<td>A15 lcs</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int lcs(String a, String b) {
        int[][] dp = new int[a.length() + 1][b.length() + 1];
        for (int i = 1; i &lt;= a.length(); i++)
            for (int j = 1; j &lt;= b.length(); j++)
                dp[i][j] = a.charAt(i-1) == b.charAt(j-1) ? dp[i-1][j-1] + 1 : Math.max(dp[i-1][j], dp[i][j-1]);
        return dp[a.length()][b.length()];
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(3, Algorithms.lcs(&quot;abcde&quot;, &quot;ace&quot;));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A15_Lcs.gif" alt="A15_Lcs" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>DynamicProgramming</strong><br><code>a18_matrix_chain</code></td>
<td><img src="docs/diagrams/A18_matrixChain.png" alt="diagram" width="220"></td>
<td>A18 matrixChain</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int matrixChain(int[] dims) {
        int n = dims.length - 1;
        int[][] dp = new int[n][n];
        for (int len = 2; len &lt;= n; len++)
            for (int i = 0; i &lt; n - len + 1; i++) {
                int j = i + len - 1; dp[i][j] = Integer.MAX_VALUE;
                for (int k = i; k &lt; j; k++)
                    dp[i][j] = Math.min(dp[i][j], dp[i][k] + dp[k+1][j] + dims[i]*dims[k+1]*dims[j+1]);
            }
        return dp[0][n-1];
    }</code></pre></td><td colspan="2"><pre><code class="language-java">// dims 10x20 x 20x30 =&gt; 6000
 assertEquals(6000, Algorithms.matrixChain(new int[]{10,20,30}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A18_MatrixChain.gif" alt="A18_MatrixChain" width="100%"></td></tr>
</table>


### Graphs


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Graphs</strong><br><code>astar</code></td>
<td>—</td>
<td>astar</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static OptionalInt astar(char[][] grid, int[] start, int[] end) {
        int m = grid.length, n = grid[0].length;
        var open = new PriorityQueue&lt;int[]&gt;(Comparator.comparingInt(a -&gt; a[2]));
        open.add(new int[]{start[0], start[1], manhattan(start[0], start[1], end)});
        var g = new HashMap&lt;String, Integer&gt;(); g.put(start[0] + &quot;,&quot; + start[1], 0);
        var seen = new HashSet&lt;String&gt;();
        while (!open.isEmpty()) {
            var cur = open.poll();
            String key = cur[0] + &quot;,&quot; + cur[1];
            if (seen.contains(key)) continue; seen.add(key);
            if (cur[0] == end[0] &amp;&amp; cur[1] == end[1]) return OptionalInt.of(cur[2] - manhattan(cur[0], cur[1], end));
            for (int[] d : new int[][]{{1,0},{-1,0},{0,1},{0,-1}}) {
                int nr = cur[0] + d[0], nc = cur[1] + d[1];
                if (nr &lt; 0 || nc &lt; 0 || nr &gt;= m || nc &gt;= n || grid[nr][nc] == &#x27;#&#x27;) continue;
                int ng = g.get(key) + 1;
                String nk = nr + &quot;,&quot; + nc;
                if (ng &lt; g.getOrDefault(nk, Integer.MAX_VALUE)) {
                    g.put(nk, ng); open.add(new int[]{nr, nc, ng + manhattan(nr, nc, end)});
                }
            }
        }
        return OptionalInt.empty();
    }</code></pre></td><td colspan="2"><pre><code class="language-java">char[][] g = {{&#x27;.&#x27;,&#x27;.&#x27;,&#x27;.&#x27;},{&#x27;.&#x27;,&#x27;#&#x27;,&#x27;.&#x27;},{&#x27;.&#x27;,&#x27;.&#x27;,&#x27;.&#x27;}};
 assertEquals(4, Algorithms.astar(g, new int[]{0,0}, new int[]{2,2}).getAsInt());</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/Astar.gif" alt="Astar" width="100%"></td></tr>
</table>


### SegmentTree


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>SegmentTree</strong><br><code>a31_segment_tree</code></td>
<td><img src="docs/diagrams/A31_segmentTree.png" alt="diagram" width="220"></td>
<td>A31 segmentTree</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class SegmentTree {
        private final int[] tree; private final int n;
        public SegmentTree(int[] a) {
            n = a.length; tree = new int[4 * n]; build(a, 1, 0, n - 1);
        }</code></pre></td><td colspan="2"><pre><code class="language-java">var st = new Algorithms.SegmentTree(new int[]{1,3,5,7,9});
 assertEquals(25, st.query(0,4));
 st.update(1, 10); assertEquals(32, st.query(0,4));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A31_SegmentTree.gif" alt="A31_SegmentTree" width="100%"></td></tr>
</table>


### Sorting


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Sorting</strong><br><code>a1_bubble_sort</code></td>
<td><img src="docs/diagrams/A1_bubbleSort.png" alt="diagram" width="220"></td>
<td>A1 bubbleSort</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static void bubbleSort(int[] a) {
        for (int i = 0; i &lt; a.length; i++)
            for (int j = 0; j &lt; a.length - 1 - i; j++)
                if (a[j] &gt; a[j + 1]) { int t = a[j]; a[j] = a[j+1]; a[j+1] = t; }
    }</code></pre></td><td colspan="2"><pre><code class="language-java">int[] a = {5,2,8,1,9}; Algorithms.bubbleSort(a);
 assertArrayEquals(new int[]{1,2,5,8,9}, a);</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A01_BubbleSort.gif" alt="A01_BubbleSort" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Sorting</strong><br><code>a21_selection_sort</code></td>
<td><img src="docs/diagrams/A21_selectionSort.png" alt="diagram" width="220"></td>
<td>A21 selectionSort</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static void selectionSort(int[] a) {
        for (int i = 0; i &lt; a.length - 1; i++) {
            int min = i;
            for (int j = i + 1; j &lt; a.length; j++) if (a[j] &lt; a[min]) min = j;
            int t = a[i]; a[i] = a[min]; a[min] = t;
        }
    }</code></pre></td><td colspan="2"><pre><code class="language-java">int[] a = {5,2,8,1,9}; Algorithms.selectionSort(a);
 assertArrayEquals(new int[]{1,2,5,8,9}, a);</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A21_SelectionSort.gif" alt="A21_SelectionSort" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Sorting</strong><br><code>a22_insertion_sort</code></td>
<td><img src="docs/diagrams/A22_insertionSort.png" alt="diagram" width="220"></td>
<td>A22 insertionSort</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static void insertionSort(int[] a) {
        for (int i = 1; i &lt; a.length; i++) {
            int key = a[i], j = i - 1;
            while (j &gt;= 0 &amp;&amp; a[j] &gt; key) { a[j + 1] = a[j]; j--; }
            a[j + 1] = key;
        }
    }</code></pre></td><td colspan="2"><pre><code class="language-java">int[] a = {5,2,8,1,9}; Algorithms.insertionSort(a);
 assertArrayEquals(new int[]{1,2,5,8,9}, a);</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A22_InsertionSort.gif" alt="A22_InsertionSort" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Sorting</strong><br><code>a3_quick_sort</code></td>
<td><img src="docs/diagrams/A3_quickSort.png" alt="diagram" width="220"></td>
<td>A3 quickSort</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static void quickSort(int[] a) { quickSort(a, 0, a.length - 1); }</code></pre></td><td colspan="2"><pre><code class="language-java">int[] a = {5,2,8,1,9}; Algorithms.quickSort(a);
 assertArrayEquals(new int[]{1,2,5,8,9}, a);</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A03_QuickSort.gif" alt="A03_QuickSort" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Sorting</strong><br><code>a4_heap_sort</code></td>
<td><img src="docs/diagrams/A4_heapSort.png" alt="diagram" width="220"></td>
<td>A4 heapSort</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static &lt;T extends Comparable&lt;? super T&gt;&gt; List&lt;T&gt; heapSort(List&lt;T&gt; input) {
        var heap = new PriorityQueue&lt;T&gt;();
        heap.addAll(input);
        var out = new ArrayList&lt;T&gt;();
        while (!heap.isEmpty()) out.add(heap.poll());
        return out;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(List.of(1,2,5,8,9), Algorithms.heapSort(List.of(5,2,8,1,9)));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A04_HeapSort.gif" alt="A04_HeapSort" width="100%"></td></tr>
</table>


### Spanning_Topo


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Spanning_Topo</strong><br><code>a17_prim</code></td>
<td><img src="docs/diagrams/A17_prim.png" alt="diagram" width="220"></td>
<td>A17 prim</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int prim(int n, int[][] edges) {
        var adj = new ArrayList&lt;List&lt;int[]&gt;&gt;();
        for (int i = 0; i &lt; n; i++) adj.add(new ArrayList&lt;&gt;());
        for (var e : edges) { adj.get(e[0]).add(new int[]{e[1], e[2]}); adj.get(e[1]).add(new int[]{e[0], e[2]}); }
        var visited = new boolean[n]; var pq = new PriorityQueue&lt;int[]&gt;((x, y) -&gt; x[1] - y[1]);
        pq.add(new int[]{0, 0}); int total = 0, count = 0;
        while (!pq.isEmpty() &amp;&amp; count &lt; n) {
            var cur = pq.poll();
            if (visited[cur[0]]) continue;
            visited[cur[0]] = true; total += cur[1]; count++;
            for (var nb : adj.get(cur[0])) if (!visited[nb[0]]) pq.add(nb);
        }
        return count == n ? total : -1;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(3, Algorithms.prim(3, new int[][]{{0,1,1},{1,2,2},{0,2,3}}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A17_Prim.gif" alt="A17_Prim" width="100%"></td></tr>
</table>


### Strings


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Strings</strong><br><code>a25_kmp</code></td>
<td><img src="docs/diagrams/A25_kmp.png" alt="diagram" width="220"></td>
<td>A25 kmp</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int kmpSearch(String text, String pat) {
        int n = text.length(), m = pat.length();
        int[] lps = new int[m];
        for (int i = 1, len = 0; i &lt; m; ) {
            if (pat.charAt(i) == pat.charAt(len)) lps[i++] = ++len;
            else if (len != 0) len = lps[len - 1]; else i++;
        }
        for (int i = 0, j = 0; i &lt; n; ) {
            if (text.charAt(i) == pat.charAt(j)) { i++; j++; if (j == m) return i - m; }
            else if (j != 0) j = lps[j - 1]; else i++;
        }
        return -1;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(2, Algorithms.kmpSearch(&quot;hello world&quot;, &quot;llo&quot;));
 assertEquals(-1, Algorithms.kmpSearch(&quot;hello&quot;, &quot;xyz&quot;));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A25_Kmp.gif" alt="A25_Kmp" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Strings</strong><br><code>a26_rabin_karp</code></td>
<td><img src="docs/diagrams/A26_rabinKarp.png" alt="diagram" width="220"></td>
<td>A26 rabinKarp</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int rabinKarp(String text, String pat) {
        final int B = 31, MOD = 1_000_000_007;
        long ph = 0, pw = 1;
        for (char c : pat.toCharArray()) { ph = (ph * B + c) % MOD; pw = (pw * B) % MOD; }
        long th = 0;
        for (int i = 0; i &lt; text.length(); i++) {
            th = (th * B + text.charAt(i)) % MOD;
            if (i &gt;= pat.length()) th = (th - pw * text.charAt(i - pat.length()) % MOD + MOD) % MOD;
            if (i &gt;= pat.length() - 1 &amp;&amp; th == ph &amp;&amp; text.substring(i - pat.length() + 1, i + 1).equals(pat))
                return i - pat.length() + 1;
        }
        return -1;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(2, Algorithms.rabinKarp(&quot;hello world&quot;, &quot;llo&quot;));
 assertEquals(-1, Algorithms.rabinKarp(&quot;hello&quot;, &quot;xyz&quot;));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A26_RabinKarp.gif" alt="A26_RabinKarp" width="100%"></td></tr>
</table>


### Trees


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Trees</strong><br><code>a16_level_order</code></td>
<td><img src="docs/diagrams/A16_levelOrder.png" alt="diagram" width="220"></td>
<td>A16 levelOrder</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class TreeNode {
        int val; TreeNode left, right;
        TreeNode(int v) { this.val = v; }</code></pre></td><td colspan="2"><pre><code class="language-java">Algorithms.TreeNode root = new Algorithms.TreeNode(1);
 root.left = new Algorithms.TreeNode(2); root.right = new Algorithms.TreeNode(3);
 assertEquals(List.of(List.of(1), List.of(2,3)), Algorithms.levelOrder(root));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A16_LevelOrder.gif" alt="A16_LevelOrder" width="100%"></td></tr>
</table>


### Tries


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Tries</strong><br><code>a27_trie</code></td>
<td><img src="docs/diagrams/A27_trie.png" alt="diagram" width="220"></td>
<td>A27 trie</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int rabinKarp(String text, String pat) {
        final int B = 31, MOD = 1_000_000_007;
        long ph = 0, pw = 1;
        for (char c : pat.toCharArray()) { ph = (ph * B + c) % MOD; pw = (pw * B) % MOD; }
        long th = 0;
        for (int i = 0; i &lt; text.length(); i++) {
            th = (th * B + text.charAt(i)) % MOD;
            if (i &gt;= pat.length()) th = (th - pw * text.charAt(i - pat.length()) % MOD + MOD) % MOD;
            if (i &gt;= pat.length() - 1 &amp;&amp; th == ph &amp;&amp; text.substring(i - pat.length() + 1, i + 1).equals(pat))
                return i - pat.length() + 1;
        }
        return -1;
    }

    /** A27: Trie (prefix tree) for autocomplete-style insert/search. */
    public static class Trie {
        private static class Node { Map&lt;Character, Node&gt; ch = new HashMap&lt;&gt;(); boolean end = false; }
        private final Node root = new Node();
        public void insert(String w) {
            Node cur = root;
            for (char c : w.toCharArray()) cur = cur.ch.computeIfAbsent(c, k -&gt; new Node());
            cur.end = true;
        }
        public boolean search(String w) {
            Node cur = root;
            for (char c : w.toCharArray()) { cur = cur.ch.get(c); if (cur == null) return false; }
            return cur.end;
        }
        public boolean startsWith(String pre) {
            Node cur = root;
            for (char c : pre.toCharArray()) { cur = cur.ch.get(c); if (cur == null) return false; }
            return true;
        }
    }</code></pre></td><td colspan="2"><pre><code class="language-java">var t = new Algorithms.Trie();
 t.insert(&quot;cat&quot;); t.insert(&quot;car&quot;);
 assertTrue(t.search(&quot;cat&quot;)); assertFalse(t.search(&quot;cap&quot;));
 assertTrue(t.startsWith(&quot;ca&quot;));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/A27_Trie.gif" alt="A27_Trie" width="100%"></td></tr>
</table>


## Single-Path


### Backtracking


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Backtracking</strong><br><code>s05_fibonacci</code></td>
<td>—</td>
<td>Q31 fib</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static long fib(int n) {
        if (n &lt; 2) return n;
        var memo = new long[n + 1];
        memo[0] = 0; memo[1] = 1;
        for (int i = 2; i &lt;= n; i++) memo[i] = memo[i - 1] + memo[i - 2];
        return memo[n];
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(55, Algorithms.fib(10));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S05_Fibonacci.gif" alt="S05_Fibonacci" width="100%"></td></tr>
</table>


### Graphs


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Graphs</strong><br><code>s03_bfs</code></td>
<td>—</td>
<td>A5 bfs</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static &lt;N&gt; List&lt;N&gt; bfs(Map&lt;N, List&lt;N&gt;&gt; graph, N start) {
        var visited = new LinkedHashSet&lt;N&gt;();
        var q = new ArrayDeque&lt;N&gt;(); q.add(start); visited.add(start);
        while (!q.isEmpty()) {
            var cur = q.poll();
            for (var nb : graph.getOrDefault(cur, List.of()))
                if (visited.add(nb)) q.add(nb);
        }
        return new ArrayList&lt;&gt;(visited);
    }</code></pre></td><td colspan="2"><pre><code class="language-java">Map&lt;Integer, List&lt;Integer&gt;&gt; g = Map.of(1, List.of(2,3), 2, List.of(4), 3, List.of(4), 4, List.of());
 assertEquals(List.of(1,2,3,4), Algorithms.bfs(g, 1));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S03_BFS.gif" alt="S03_BFS" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Graphs</strong><br><code>s09_dfs</code></td>
<td>—</td>
<td>A6 dfs</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int numIslands(char[][] grid) {
        int count = 0;
        for (int r = 0; r &lt; grid.length; r++)
            for (int c = 0; c &lt; grid[0].length; c++)
                if (grid[r][c] == &#x27;1&#x27;) { count++; dfs(grid, r, c); }
        return count;
    }
    private static void dfs(char[][] g, int r, int c) {
        if (r &lt; 0 || c &lt; 0 || r &gt;= g.length || c &gt;= g[0].length || g[r][c] != &#x27;1&#x27;) return;
        g[r][c] = &#x27;0&#x27;;
        dfs(g, r + 1, c); dfs(g, r - 1, c); dfs(g, r, c + 1); dfs(g, r, c - 1);
    }</code></pre></td><td colspan="2"><pre><code class="language-java">Map&lt;String, List&lt;String&gt;&gt; g = Map.of(&quot;A&quot;, List.of(&quot;B&quot;,&quot;C&quot;), &quot;B&quot;, List.of(&quot;D&quot;), &quot;C&quot;, List.of(), &quot;D&quot;, List.of());
 assertEquals(List.of(&quot;A&quot;,&quot;C&quot;,&quot;B&quot;,&quot;D&quot;), Algorithms.dfs(g, &quot;A&quot;));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S09_DFS.gif" alt="S09_DFS" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Graphs</strong><br><code>s13_num_islands</code></td>
<td>—</td>
<td>Q26 numIslands</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int numIslands(char[][] grid) {
        int count = 0;
        for (int r = 0; r &lt; grid.length; r++)
            for (int c = 0; c &lt; grid[0].length; c++)
                if (grid[r][c] == &#x27;1&#x27;) { count++; dfs(grid, r, c); }
        return count;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">char[][] g = {{&#x27;1&#x27;,&#x27;1&#x27;,&#x27;0&#x27;},{&#x27;0&#x27;,&#x27;1&#x27;,&#x27;0&#x27;},{&#x27;0&#x27;,&#x27;0&#x27;,&#x27;0&#x27;}};
 assertEquals(1, Algorithms.numIslands(g));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S13_NumIslands.gif" alt="S13_NumIslands" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Graphs</strong><br><code>s14_dijkstra</code></td>
<td>—</td>
<td>Q29 dijkstra</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int dijkstra(int n, int[][] edges, int src, int dst) {
        var adj = new ArrayList&lt;List&lt;int[]&gt;&gt;();
        for (int i = 0; i &lt; n; i++) adj.add(new ArrayList&lt;&gt;());
        for (var e : edges) { adj.get(e[0]).add(new int[]{e[1], e[2]}); adj.get(e[1]).add(new int[]{e[0], e[2]}); }
        var dist = new int[n]; Arrays.fill(dist, Integer.MAX_VALUE); dist[src] = 0;
        var pq = new PriorityQueue&lt;int[]&gt;((a, b) -&gt; a[1] - b[1]); pq.add(new int[]{src, 0});
        while (!pq.isEmpty()) {
            var cur = pq.poll();
            if (cur[0] == dst) return cur[1];
            if (cur[1] &gt; dist[cur[0]]) continue;
            for (var nb : adj.get(cur[0])) if (cur[1] + nb[1] &lt; dist[nb[0]]) {
                dist[nb[0]] = cur[1] + nb[1]; pq.add(new int[]{nb[0], dist[nb[0]]});
            }
        }
        return -1;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">int[][] e = {{0,1,4},{0,2,1},{2,1,2},{1,3,1},{2,3,5}};
 assertEquals(4, Algorithms.dijkstra(4, e, 0, 3));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S14_Dijkstra.gif" alt="S14_Dijkstra" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Graphs</strong><br><code>s15_cycle_undirected</code></td>
<td>—</td>
<td>Q31 cycleUndirected</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static boolean hasCycleUndirected(int n, int[][] edges) {
        var adj = new ArrayList&lt;List&lt;Integer&gt;&gt;();
        for (int i = 0; i &lt; n; i++) adj.add(new ArrayList&lt;&gt;());
        for (var e : edges) { adj.get(e[0]).add(e[1]); adj.get(e[1]).add(e[0]); }
        var seen = new boolean[n];
        for (int i = 0; i &lt; n; i++)
            if (!seen[i] &amp;&amp; dfsCycle(adj, i, -1, seen)) return true;
        return false;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertTrue(Algorithms.hasCycleUndirected(3, new int[][]{{0,1},{1,2},{2,0}}));
 assertFalse(Algorithms.hasCycleUndirected(3, new int[][]{{0,1},{1,2}}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S15_CycleUndirected.gif" alt="S15_CycleUndirected" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Graphs</strong><br><code>s16_bipartite</code></td>
<td>—</td>
<td>Q32 bipartite</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static boolean isBipartite(int n, int[][] edges) {
        var adj = new ArrayList&lt;List&lt;Integer&gt;&gt;();
        for (int i = 0; i &lt; n; i++) adj.add(new ArrayList&lt;&gt;());
        for (var e : edges) { adj.get(e[0]).add(e[1]); adj.get(e[1]).add(e[0]); }
        int[] color = new int[n];
        for (int i = 0; i &lt; n; i++) {
            if (color[i] != 0) continue;
            color[i] = 1; var q = new ArrayDeque&lt;Integer&gt;(); q.add(i);
            while (!q.isEmpty()) {
                int u = q.poll();
                for (int v : adj.get(u)) {
                    if (color[v] == 0) { color[v] = -color[u]; q.add(v); }
                    else if (color[v] == color[u]) return false;
                }
            }
        }
        return true;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertTrue(Algorithms.isBipartite(4, new int[][]{{0,1},{1,2},{2,3},{3,0}}));
 assertFalse(Algorithms.isBipartite(3, new int[][]{{0,1},{1,2},{2,0}}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S16_Bipartite.gif" alt="S16_Bipartite" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Graphs</strong><br><code>s17_connected_components</code></td>
<td>—</td>
<td>Q33 connectedComponents</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int connectedComponents(int n, int[][] edges) {
        var uf = new UnionFind(n);
        for (var e : edges) uf.union(e[0], e[1]);
        int count = 0;
        for (int i = 0; i &lt; n; i++) if (uf.find(i) == i) count++;
        return count;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(2, Algorithms.connectedComponents(5, new int[][]{{0,1},{1,2},{3,4}}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S17_ConnectedComponents.gif" alt="S17_ConnectedComponents" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Graphs</strong><br><code>s18_bridges</code></td>
<td>—</td>
<td>Q34 bridges</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static List&lt;List&lt;Integer&gt;&gt; findBridges(int n, int[][] edges) {
        var adj = new ArrayList&lt;List&lt;Integer&gt;&gt;();
        for (int i = 0; i &lt; n; i++) adj.add(new ArrayList&lt;&gt;());
        for (var e : edges) { adj.get(e[0]).add(e[1]); adj.get(e[1]).add(e[0]); }
        int[] disc = new int[n], low = new int[n]; int[] time = {0};
        boolean[] visited = new boolean[n];
        var bridges = new ArrayList&lt;List&lt;Integer&gt;&gt;();
        for (int i = 0; i &lt; n; i++)
            if (!visited[i]) tarjan(adj, i, -1, disc, low, time, visited, bridges);
        return bridges;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">// path 0-1-2 has bridge [0,1] and [1,2]
 var b = Algorithms.findBridges(3, new int[][]{{0,1},{1,2}});
 assertEquals(2, b.size());</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S18_Bridges.gif" alt="S18_Bridges" width="100%"></td></tr>
</table>


### LinkedLists


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>LinkedLists</strong><br><code>s07_reverse_list</code></td>
<td>—</td>
<td>Q19 reverseList</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class ListNode {
        int val; ListNode next;
        ListNode(int v) { this.val = v; }</code></pre></td><td colspan="2"><pre><code class="language-java">var h = new Algorithms.ListNode(1); h.next = new Algorithms.ListNode(2); h.next.next = new Algorithms.ListNode(3);
 var r = Algorithms.reverseList(h);
 assertEquals(3, r.val); assertEquals(2, r.next.val); assertEquals(1, r.next.next.val);</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S07_ReverseLinkedList.gif" alt="S07_ReverseLinkedList" width="100%"></td></tr>
</table>


### NumberTheory


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>NumberTheory</strong><br><code>s08_sieve</code></td>
<td>—</td>
<td>A8 sieve</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static List&lt;Integer&gt; sieve(int n) {
        boolean[] prime = new boolean[n + 1];
        Arrays.fill(prime, true);
        for (int p = 2; p * p &lt;= n; p++)
            if (prime[p]) for (int i = p * p; i &lt;= n; i += p) prime[i] = false;
        var out = new ArrayList&lt;Integer&gt;();
        for (int i = 2; i &lt;= n; i++) if (prime[i]) out.add(i);
        return out;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(List.of(2,3,5,7,11,13,17,19), Algorithms.sieve(20));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S08_SieveOfEratosthenes.gif" alt="S08_SieveOfEratosthenes" width="100%"></td></tr>
</table>


### Searching


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Searching</strong><br><code>s01_binary_search</code></td>
<td>—</td>
<td>Q15 binarySearch</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int binarySearch(int[] nums, int target) {
        int l = 0, r = nums.length - 1;
        while (l &lt;= r) {
            int m = l + (r - l) / 2;
            if (nums[m] == target) return m;
            if (nums[m] &lt; target) l = m + 1; else r = m - 1;
        }
        return -1;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertEquals(4, Algorithms.binarySearch(new int[]{-1,0,3,5,9,12}, 9));
 assertEquals(-1, Algorithms.binarySearch(new int[]{-1,0,3,5,9,12}, 2));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S01_BinarySearch.gif" alt="S01_BinarySearch" width="100%"></td></tr>
</table>


### Sorting


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Sorting</strong><br><code>s02_merge_sort</code></td>
<td>—</td>
<td>A2 mergeSort</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int[] mergeSort(int[] a) {
        if (a.length &lt; 2) return a;
        int mid = a.length / 2;
        int[] left = mergeSort(Arrays.copyOfRange(a, 0, mid));
        int[] right = mergeSort(Arrays.copyOfRange(a, mid, a.length));
        return mergeSorted(left, right);
    }</code></pre></td><td colspan="2"><pre><code class="language-java">assertArrayEquals(new int[]{1,2,5,8,9}, Algorithms.mergeSort(new int[]{5,2,8,1,9}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S02_MergeSort.gif" alt="S02_MergeSort" width="100%"></td></tr>
</table>


### Spanning_Topo


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Spanning_Topo</strong><br><code>s11_kruskal</code></td>
<td>—</td>
<td>A13 kruskal</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int kruskal(int n, int[][] edges) {
        Arrays.sort(edges, (a, b) -&gt; Integer.compare(a[2], b[2]));
        var uf = new UnionFind(n); int total = 0, count = 0;
        for (var e : edges) if (uf.union(e[0], e[1])) { total += e[2]; count++; }
        return count == n - 1 ? total : -1;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">// MST of triangle 0-1(1),1-2(2),0-2(3) =&gt; 1+2=3
 assertEquals(3, Algorithms.kruskal(3, new int[][]{{0,1,1},{1,2,2},{0,2,3}}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S11_Kruskal.gif" alt="S11_Kruskal" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Spanning_Topo</strong><br><code>s12_topo_sort</code></td>
<td>—</td>
<td>A12 topoSort</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static List&lt;Integer&gt; topoSort(int n, int[][] edges) {
        var adj = new ArrayList&lt;List&lt;Integer&gt;&gt;();
        for (int i = 0; i &lt; n; i++) adj.add(new ArrayList&lt;&gt;());
        int[] indeg = new int[n];
        for (var e : edges) { adj.get(e[0]).add(e[1]); indeg[e[1]]++; }
        var q = IntStream.range(0, n).filter(i -&gt; indeg[i] == 0).boxed().collect(Collectors.toCollection(ArrayDeque::new));
        var out = new ArrayList&lt;Integer&gt;();
        while (!q.isEmpty()) {
            int u = q.poll(); out.add(u);
            for (int v : adj.get(u)) if (--indeg[v] == 0) q.add(v);
        }
        return out.size() == n ? out : List.of();
    }</code></pre></td><td colspan="2"><pre><code class="language-java">// 0-&gt;1, 0-&gt;2, 1-&gt;3, 2-&gt;3
 assertEquals(List.of(0,1,2,3), Algorithms.topoSort(4, new int[][]{{0,1},{0,2},{1,3},{2,3}}));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S12_TopoSort.gif" alt="S12_TopoSort" width="100%"></td></tr>
</table>


### Stacks_Queues


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Stacks_Queues</strong><br><code>s06_valid_parentheses</code></td>
<td>—</td>
<td>Q13 isValidParentheses</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static boolean isValidParentheses(String s) {
        var stack = new ArrayDeque&lt;Character&gt;();
        for (char c : s.toCharArray()) {
            if (c == &#x27;(&#x27; || c == &#x27;[&#x27; || c == &#x27;{&#x27;) stack.push(c);
            else if (stack.isEmpty() || !matches(stack.pop(), c)) return false;
        }
        return stack.isEmpty();
    }
    private static boolean matches(char open, char close) {
        return (open == &#x27;(&#x27; &amp;&amp; close == &#x27;)&#x27;) || (open == &#x27;[&#x27; &amp;&amp; close == &#x27;]&#x27;) || (open == &#x27;{&#x27; &amp;&amp; close == &#x27;}&#x27;);
    }

    /** Q14: encode/decode run-length (records). */
    public record RLE(String encoded) {}
    public static RLE runLengthEncode(String s) {
        if (s.isEmpty()) return new RLE(&quot;&quot;);
        var sb = new StringBuilder();
        int count = 1;
        for (int i = 1; i &lt;= s.length(); i++) {
            if (i &lt; s.length() &amp;&amp; s.charAt(i) == s.charAt(i - 1)) count++;
            else { sb.append(s.charAt(i - 1)).append(count); count = 1; }
        }
        return new RLE(sb.toString());
    }

    // ===================================================================
    // SECTION 4 — Binary Search &amp; Sorted (Q15-Q18)
    // ===================================================================

    /** Q15: binary search. */
    public static int binarySearch(int[] nums, int target) {
        int l = 0, r = nums.length - 1;
        while (l &lt;= r) {
            int m = l + (r - l) / 2;
            if (nums[m] == target) return m;
            if (nums[m] &lt; target) l = m + 1; else r = m - 1;
        }
        return -1;
    }

    /** Q16: search in rotated sorted array. */
    public static int searchRotated(int[] nums, int target) {
        int l = 0, r = nums.length - 1;
        while (l &lt;= r) {
            int m = l + (r - l) / 2;
            if (nums[m] == target) return m;
            if (nums[l] &lt;= nums[m]) {
                if (target &gt;= nums[l] &amp;&amp; target &lt; nums[m]) r = m - 1; else l = m + 1;
            } else {
                if (target &gt; nums[m] &amp;&amp; target &lt;= nums[r]) l = m + 1; else r = m - 1;
            }
        }
        return -1;
    }

    /** Q17: first bad version (lower_bound). */
    public static int firstBadVersion(int n, IntPredicate isBad) {
        int l = 1, r = n;
        while (l &lt; r) {
            int m = l + (r - l) / 2;
            if (isBad.test(m)) r = m; else l = m + 1;
        }
        return l;
    }

    /** Q18: median of two sorted arrays (Optional when empty). */
    public static OptionalDouble medianOfSorted(int[] a, int[] b) {
        if (a.length == 0 &amp;&amp; b.length == 0) return OptionalDouble.empty();
        var merged = IntStream.concat(IntStream.of(a), IntStream.of(b)).sorted().toArray();
        int n = merged.length;
        return OptionalDouble.of(n % 2 == 1 ? merged[n / 2]
                : (merged[n / 2 - 1] + merged[n / 2]) / 2.0);
    }

    // ===================================================================
    // SECTION 5 — Linked Lists (Q19-Q22)
    // ===================================================================

    /** Q19: singly-linked list node + reverse. */
    public static class ListNode {
        int val; ListNode next;
        ListNode(int v) { this.val = v; }
    }
    public static ListNode reverseList(ListNode head) {
        ListNode prev = null;
        while (head != null) { var next = head.next; head.next = prev; prev = head; head = next; }
        return prev;
    }

    /** Q20: detect cycle (Floyd). */
    public static boolean hasCycle(ListNode head) {
        var slow = head; var fast = head;
        while (fast != null &amp;&amp; fast.next != null) {
            slow = slow.next; fast = fast.next.next;
            if (slow == fast) return true;
        }
        return false;
    }

    /** Q21: merge two sorted lists (recursive + pattern matching style). */
    public static ListNode mergeTwoLists(ListNode a, ListNode b) {
        if (a == null) return b;
        if (b == null) return a;
        if (a.val &lt;= b.val) { a.next = mergeTwoLists(a.next, b); return a; }
        b.next = mergeTwoLists(a, b.next); return b;
    }

    /** Q22: remove Nth from end (two pointers). */
    public static ListNode removeNthFromEnd(ListNode head, int n) {
        var dummy = new ListNode(0); dummy.next = head;
        var first = dummy; var second = dummy;
        for (int i = 0; i &lt;= n; i++) first = first.next;
        while (first != null) { first = first.next; second = second.next; }
        second.next = second.next.next;
        return dummy.next;
    }

    // ===================================================================
    // SECTION 6 — Trees &amp; Graphs (Q23-Q30)
    // ===================================================================

    /** Q23: binary tree node + max depth. */
    public static class TreeNode {
        int val; TreeNode left, right;
        TreeNode(int v) { this.val = v; }
    }
    public static int maxDepth(TreeNode root) {
        return root == null ? 0 : 1 + Math.max(maxDepth(root.left), maxDepth(root.right));
    }

    /** Q24: inorder traversal (Stream-flattened). */
    public static List&lt;Integer&gt; inorder(TreeNode root) {
        return root == null ? List.of()
                : Stream.concat(Stream.concat(inorder(root.left).stream(), Stream.of(root.val)),
                                 inorder(root.right).stream()).toList();
    }

    /** Q25: is same tree. */
    public static boolean isSameTree(TreeNode p, TreeNode q) {
        if (p == null || q == null) return p == q;
        return p.val == q.val &amp;&amp; isSameTree(p.left, q.left) &amp;&amp; isSameTree(p.right, q.right);
    }

    /** Q26: number of islands (DFS grid). */
    public static int numIslands(char[][] grid) {
        int count = 0;
        for (int r = 0; r &lt; grid.length; r++)
            for (int c = 0; c &lt; grid[0].length; c++)
                if (grid[r][c] == &#x27;1&#x27;) { count++; dfs(grid, r, c); }
        return count;
    }
    private static void dfs(char[][] g, int r, int c) {
        if (r &lt; 0 || c &lt; 0 || r &gt;= g.length || c &gt;= g[0].length || g[r][c] != &#x27;1&#x27;) return;
        g[r][c] = &#x27;0&#x27;;
        dfs(g, r + 1, c); dfs(g, r - 1, c); dfs(g, r, c + 1); dfs(g, r, c - 1);
    }

    /** Q27: clone graph (BFS + map). */
    public static class GraphNode {
        int val; List&lt;GraphNode&gt; neighbors = new ArrayList&lt;&gt;();
        GraphNode(int v) { this.val = v; }
    }
    public static GraphNode cloneGraph(GraphNode node) {
        if (node == null) return null;
        var map = new HashMap&lt;GraphNode, GraphNode&gt;();
        var q = new ArrayDeque&lt;GraphNode&gt;();
        map.put(node, new GraphNode(node.val));
        q.add(node);
        while (!q.isEmpty()) {
            var cur = q.poll();
            for (var nb : cur.neighbors) {
                if (!map.containsKey(nb)) {
                    map.put(nb, new GraphNode(nb.val));
                    q.add(nb);
                }
                map.get(cur).neighbors.add(map.get(nb));
            }
        }
        return map.get(node);
    }

    /** Q28: course schedule (topological sort / Kahn). */
    public static boolean canFinish(int numCourses, int[][] prerequisites) {
        var adj = new ArrayList&lt;List&lt;Integer&gt;&gt;();
        for (int i = 0; i &lt; numCourses; i++) adj.add(new ArrayList&lt;&gt;());
        int[] indeg = new int[numCourses];
        for (var p : prerequisites) { adj.get(p[1]).add(p[0]); indeg[p[0]]++; }
        var q = IntStream.range(0, numCourses).filter(i -&gt; indeg[i] == 0).boxed().collect(Collectors.toCollection(ArrayDeque::new));
        int visited = 0;
        while (!q.isEmpty()) {
            int u = q.poll(); visited++;
            for (int v : adj.get(u)) if (--indeg[v] == 0) q.add(v);
        }
        return visited == numCourses;
    }

    /** Q29: Dijkstra shortest path (priority queue). */
    public static int dijkstra(int n, int[][] edges, int src, int dst) {
        var adj = new ArrayList&lt;List&lt;int[]&gt;&gt;();
        for (int i = 0; i &lt; n; i++) adj.add(new ArrayList&lt;&gt;());
        for (var e : edges) { adj.get(e[0]).add(new int[]{e[1], e[2]}); adj.get(e[1]).add(new int[]{e[0], e[2]}); }
        var dist = new int[n]; Arrays.fill(dist, Integer.MAX_VALUE); dist[src] = 0;
        var pq = new PriorityQueue&lt;int[]&gt;((a, b) -&gt; a[1] - b[1]); pq.add(new int[]{src, 0});
        while (!pq.isEmpty()) {
            var cur = pq.poll();
            if (cur[0] == dst) return cur[1];
            if (cur[1] &gt; dist[cur[0]]) continue;
            for (var nb : adj.get(cur[0])) if (cur[1] + nb[1] &lt; dist[nb[0]]) {
                dist[nb[0]] = cur[1] + nb[1]; pq.add(new int[]{nb[0], dist[nb[0]]});
            }
        }
        return -1;
    }

    /** Q30: BFS shortest path in unweighted grid (Optional). */
    public static OptionalInt shortestPath(char[][] grid, int[] start, int[] end) {
        if (grid[start[0]][start[1]] == &#x27;#&#x27; || grid[end[0]][end[1]] == &#x27;#&#x27;) return OptionalInt.empty();
        var q = new ArrayDeque&lt;int[]&gt;(); q.add(new int[]{start[0], start[1], 0});
        var seen = new HashSet&lt;String&gt;(); seen.add(start[0] + &quot;,&quot; + start[1]);
        while (!q.isEmpty()) {
            var cur = q.poll();
            if (cur[0] == end[0] &amp;&amp; cur[1] == end[1]) return OptionalInt.of(cur[2]);
            for (int[] d : new int[][]{{1,0},{-1,0},{0,1},{0,-1}}) {
                int nr = cur[0] + d[0], nc = cur[1] + d[1];
                String key = nr + &quot;,&quot; + nc;
                if (nr &gt;= 0 &amp;&amp; nc &gt;= 0 &amp;&amp; nr &lt; grid.length &amp;&amp; nc &lt; grid[0].length
                        &amp;&amp; grid[nr][nc] != &#x27;#&#x27; &amp;&amp; seen.add(key))
                    q.add(new int[]{nr, nc, cur[2] + 1});
            }
        }
        return OptionalInt.empty();
    }

    // ===================================================================
    // SECTION 7 — Dynamic Programming (Q31-Q36)
    // ===================================================================

    /** Q31: fibonacci (memoized, iterative fill to avoid self-referential lambda). */
    public static long fib(int n) {
        if (n &lt; 2) return n;
        var memo = new long[n + 1];
        memo[0] = 0; memo[1] = 1;
        for (int i = 2; i &lt;= n; i++) memo[i] = memo[i - 1] + memo[i - 2];
        return memo[n];
    }

    /** Q32: climb stairs. */
    public static int climbStairs(int n) {
        if (n &lt; 3) return n;
        int a = 1, b = 2;
        for (int i = 3; i &lt;= n; i++) { int t = a + b; a = b; b = t; }
        return b;
    }

    /** Q33: coin change (min coins, Stream min). */
    public static int coinChange(int[] coins, int amount) {
        int[] dp = new int[amount + 1]; Arrays.fill(dp, amount + 1); dp[0] = 0;
        for (int a = 1; a &lt;= amount; a++)
            for (int c : coins) if (c &lt;= a) dp[a] = Math.min(dp[a], dp[a - c] + 1);
        return dp[amount] &gt; amount ? -1 : dp[amount];
    }

    /** Q34: longest increasing subsequence (Stream). */
    public static int lengthOfLIS(int[] nums) {
        int[] dp = new int[nums.length];
        int len = 0;
        for (int x : nums) {
            int i = Arrays.binarySearch(dp, 0, len, x);
            if (i &lt; 0) i = -(i + 1);
            dp[i] = x;
            if (i == len) len++;
        }
        return len;
    }

    /** Q35: edit distance. */
    public static int editDistance(String a, String b) {
        int[][] dp = new int[a.length() + 1][b.length() + 1];
        for (int i = 0; i &lt;= a.length(); i++) dp[i][0] = i;
        for (int j = 0; j &lt;= b.length(); j++) dp[0][j] = j;
        for (int i = 1; i &lt;= a.length(); i++)
            for (int j = 1; j &lt;= b.length(); j++)
                dp[i][j] = Math.min(Math.min(dp[i-1][j] + 1, dp[i][j-1] + 1),
                        dp[i-1][j-1] + (a.charAt(i-1) == b.charAt(j-1) ? 0 : 1));
        return dp[a.length()][b.length()];
    }

    /** Q36: knapsack 0/1 (records for clarity). */
    public record KnapsackResult(int value, List&lt;Integer&gt; items) {}
    public static KnapsackResult knapsack(int[] weights, int[] values, int capacity) {
        int n = values.length;
        int[][] dp = new int[n + 1][capacity + 1];
        for (int i = 1; i &lt;= n; i++)
            for (int w = 0; w &lt;= capacity; w++)
                dp[i][w] = w &gt;= weights[i-1]
                        ? Math.max(dp[i-1][w], dp[i-1][w-weights[i-1]] + values[i-1]) : dp[i-1][w];
        int w = capacity; var items = new ArrayList&lt;Integer&gt;();
        for (int i = n; i &gt; 0 &amp;&amp; dp[i][w] &gt; 0; i--)
            if (dp[i][w] != dp[i-1][w]) { items.add(i-1); w -= weights[i-1]; }
        Collections.reverse(items);
        return new KnapsackResult(dp[n][capacity], items);
    }

    // ===================================================================
    // SECTION 8 — Bit Manipulation &amp; Math (Q37-Q40)
    // ===================================================================

    /** Q37: single number (XOR). */
    public static int singleNumber(int[] nums) {
        return Arrays.stream(nums).reduce(0, (a, b) -&gt; a ^ b);
    }

    /** Q38: count bits set (Brian Kernighan). */
    public static int countBits(int n) {
        int c = 0;
        while (n != 0) { n &amp;= n - 1; c++; }
        return c;
    }

    /** Q39: power of two. */
    public static boolean isPowerOfTwo(int n) {
        return n &gt; 0 &amp;&amp; (n &amp; (n - 1)) == 0;
    }

    /** Q40: reverse bits. */
    public static int reverseBits(int n) {
        int r = 0;
        for (int i = 0; i &lt; 32; i++) { r = (r &lt;&lt; 1) | (n &amp; 1); n &gt;&gt;= 1; }
        return r;
    }

    // ===================================================================
    // SECTION 9 — 20 Core Algorithms (A1-A20) from roadmap + gaps
    // ===================================================================

    /** A1: bubble sort. */
    public static void bubbleSort(int[] a) {
        for (int i = 0; i &lt; a.length; i++)
            for (int j = 0; j &lt; a.length - 1 - i; j++)
                if (a[j] &gt; a[j + 1]) { int t = a[j]; a[j] = a[j+1]; a[j+1] = t; }
    }

    /** A2: merge sort (generic comparator via natural order of Integers). */
    public static int[] mergeSort(int[] a) {
        if (a.length &lt; 2) return a;
        int mid = a.length / 2;
        int[] left = mergeSort(Arrays.copyOfRange(a, 0, mid));
        int[] right = mergeSort(Arrays.copyOfRange(a, mid, a.length));
        return mergeSorted(left, right);
    }
    private static int[] mergeSorted(int[] l, int[] r) {
        int[] out = new int[l.length + r.length]; int i = 0, j = 0, k = 0;
        while (i &lt; l.length &amp;&amp; j &lt; r.length) out[k++] = l[i] &lt;= r[j] ? l[i++] : r[j++];
        while (i &lt; l.length) out[k++] = l[i++];
        while (j &lt; r.length) out[k++] = r[j++];
        return out;
    }

    /** A3: quick sort (median-of-three-ish, in-place). */
    public static void quickSort(int[] a) { quickSort(a, 0, a.length - 1); }
    private static void quickSort(int[] a, int lo, int hi) {
        if (lo &gt;= hi) return;
        int p = partition(a, lo, hi); quickSort(a, lo, p - 1); quickSort(a, p + 1, hi);
    }
    private static int partition(int[] a, int lo, int hi) {
        int pivot = a[hi]; int i = lo;
        for (int j = lo; j &lt; hi; j++) if (a[j] &lt;= pivot) { int t = a[i]; a[i] = a[j]; a[j] = t; i++; }
        int t = a[i]; a[i] = a[hi]; a[hi] = t; return i;
    }

    /** A4: binary heap sort (min-heap) — ascending. */
    public static &lt;T extends Comparable&lt;? super T&gt;&gt; List&lt;T&gt; heapSort(List&lt;T&gt; input) {
        var heap = new PriorityQueue&lt;T&gt;();
        heap.addAll(input);
        var out = new ArrayList&lt;T&gt;();
        while (!heap.isEmpty()) out.add(heap.poll());
        return out;
    }

    /** A5: breadth-first search on adjacency list (generic node type). */
    public static &lt;N&gt; List&lt;N&gt; bfs(Map&lt;N, List&lt;N&gt;&gt; graph, N start) {
        var visited = new LinkedHashSet&lt;N&gt;();
        var q = new ArrayDeque&lt;N&gt;(); q.add(start); visited.add(start);
        while (!q.isEmpty()) {
            var cur = q.poll();
            for (var nb : graph.getOrDefault(cur, List.of()))
                if (visited.add(nb)) q.add(nb);
        }
        return new ArrayList&lt;&gt;(visited);
    }

    /** A6: depth-first search (generic). */
    public static &lt;N&gt; List&lt;N&gt; dfs(Map&lt;N, List&lt;N&gt;&gt; graph, N start) {
        var visited = new LinkedHashSet&lt;N&gt;();
        var stack = new ArrayDeque&lt;N&gt;(); stack.push(start);
        while (!stack.isEmpty()) {
            var cur = stack.pop();
            if (visited.add(cur))
                for (var nb : graph.getOrDefault(cur, List.of())) if (!visited.contains(nb)) stack.push(nb);
        }
        return new ArrayList&lt;&gt;(visited);
    }

    /** A7: union-find (disjoint set) with path compression + rank. */
    public static final class UnionFind {
        private final int[] parent, rank;
        public UnionFind(int n) { parent = new int[n]; rank = new int[n]; for (int i = 0; i &lt; n; i++) parent[i] = i; }
        public int find(int x) { while (parent[x] != x) { parent[x] = parent[parent[x]]; x = parent[x]; } return x; }
        public boolean union(int a, int b) {
            int ra = find(a), rb = find(b);
            if (ra == rb) return false;
            if (rank[ra] &lt; rank[rb]) parent[ra] = rb;
            else if (rank[ra] &gt; rank[rb]) parent[rb] = ra;
            else { parent[rb] = ra; rank[ra]++; }
            return true;
        }
    }

    /** A8: sieve of Eratosthenes. */
    public static List&lt;Integer&gt; sieve(int n) {
        boolean[] prime = new boolean[n + 1];
        Arrays.fill(prime, true);
        for (int p = 2; p * p &lt;= n; p++)
            if (prime[p]) for (int i = p * p; i &lt;= n; i += p) prime[i] = false;
        var out = new ArrayList&lt;Integer&gt;();
        for (int i = 2; i &lt;= n; i++) if (prime[i]) out.add(i);
        return out;
    }

    /** A9: Euclidean GCD. */
    public static int gcd(int a, int b) { while (b != 0) { int t = b; b = a % b; a = t; } return Math.abs(a); }

    /** A10: modular exponentiation (fast pow). */
    public static long modPow(long base, long exp, long mod) {
        long result = 1; base %= mod;
        while (exp &gt; 0) {
            if ((exp &amp; 1) == 1) result = (result * base) % mod;
            base = (base * base) % mod; exp &gt;&gt;= 1;
        }
        return result;
    }

    /** A11: sliding window maximum (deque). */
    public static int[] slidingWindowMax(int[] a, int k) {
        if (a.length == 0) return new int[0];
        var dq = new ArrayDeque&lt;Integer&gt;();
        int[] out = new int[a.length - k + 1];
        for (int i = 0; i &lt; a.length; i++) {
            while (!dq.isEmpty() &amp;&amp; dq.peekFirst() &lt; i - k + 1) dq.pollFirst();
            while (!dq.isEmpty() &amp;&amp; a[dq.peekLast()] &lt;= a[i]) dq.pollLast();
            dq.addLast(i);
            if (i &gt;= k - 1) out[i - k + 1] = a[dq.peekFirst()];
        }
        return out;
    }

    /** A12: topological sort (generics over Comparable-friendly node ids). */
    public static List&lt;Integer&gt; topoSort(int n, int[][] edges) {
        var adj = new ArrayList&lt;List&lt;Integer&gt;&gt;();
        for (int i = 0; i &lt; n; i++) adj.add(new ArrayList&lt;&gt;());
        int[] indeg = new int[n];
        for (var e : edges) { adj.get(e[0]).add(e[1]); indeg[e[1]]++; }
        var q = IntStream.range(0, n).filter(i -&gt; indeg[i] == 0).boxed().collect(Collectors.toCollection(ArrayDeque::new));
        var out = new ArrayList&lt;Integer&gt;();
        while (!q.isEmpty()) {
            int u = q.poll(); out.add(u);
            for (int v : adj.get(u)) if (--indeg[v] == 0) q.add(v);
        }
        return out.size() == n ? out : List.of();
    }

    /** A13: Kruskal&#x27;s MST (uses UnionFind). */
    public static int kruskal(int n, int[][] edges) {
        Arrays.sort(edges, (a, b) -&gt; Integer.compare(a[2], b[2]));
        var uf = new UnionFind(n); int total = 0, count = 0;
        for (var e : edges) if (uf.union(e[0], e[1])) { total += e[2]; count++; }
        return count == n - 1 ? total : -1;
    }

    /** A14: binary exponentiation (non-modular). */
    public static long pow(long base, long exp) {
        long result = 1;
        while (exp &gt; 0) { if ((exp &amp; 1) == 1) result *= base; base *= base; exp &gt;&gt;= 1; }
        return result;
    }

    /** A15: longest common subsequence. */
    public static int lcs(String a, String b) {
        int[][] dp = new int[a.length() + 1][b.length() + 1];
        for (int i = 1; i &lt;= a.length(); i++)
            for (int j = 1; j &lt;= b.length(); j++)
                dp[i][j] = a.charAt(i-1) == b.charAt(j-1) ? dp[i-1][j-1] + 1 : Math.max(dp[i-1][j], dp[i][j-1]);
        return dp[a.length()][b.length()];
    }

    /** A16: binary tree level-order traversal (List of levels). */
    public static List&lt;List&lt;Integer&gt;&gt; levelOrder(TreeNode root) {
        var result = new ArrayList&lt;List&lt;Integer&gt;&gt;();
        if (root == null) return result;
        var q = new ArrayDeque&lt;TreeNode&gt;(); q.add(root);
        while (!q.isEmpty()) {
            int size = q.size(); var level = new ArrayList&lt;Integer&gt;();
            for (int i = 0; i &lt; size; i++) {
                var n = q.poll(); level.add(n.val);
                if (n.left != null) q.add(n.left);
                if (n.right != null) q.add(n.right);
            }
            result.add(level);
        }
        return result;
    }

    /** A17: minimum spanning tree (Prim) — returns total weight or -1. */
    public static int prim(int n, int[][] edges) {
        var adj = new ArrayList&lt;List&lt;int[]&gt;&gt;();
        for (int i = 0; i &lt; n; i++) adj.add(new ArrayList&lt;&gt;());
        for (var e : edges) { adj.get(e[0]).add(new int[]{e[1], e[2]}); adj.get(e[1]).add(new int[]{e[0], e[2]}); }
        var visited = new boolean[n]; var pq = new PriorityQueue&lt;int[]&gt;((x, y) -&gt; x[1] - y[1]);
        pq.add(new int[]{0, 0}); int total = 0, count = 0;
        while (!pq.isEmpty() &amp;&amp; count &lt; n) {
            var cur = pq.poll();
            if (visited[cur[0]]) continue;
            visited[cur[0]] = true; total += cur[1]; count++;
            for (var nb : adj.get(cur[0])) if (!visited[nb[0]]) pq.add(nb);
        }
        return count == n ? total : -1;
    }

    /** A18: matrix chain multiplication (DP from DSA_Advanced_Gaps.md). */
    public static int matrixChain(int[] dims) {
        int n = dims.length - 1;
        int[][] dp = new int[n][n];
        for (int len = 2; len &lt;= n; len++)
            for (int i = 0; i &lt; n - len + 1; i++) {
                int j = i + len - 1; dp[i][j] = Integer.MAX_VALUE;
                for (int k = i; k &lt; j; k++)
                    dp[i][j] = Math.min(dp[i][j], dp[i][k] + dp[k+1][j] + dims[i]*dims[k+1]*dims[j+1]);
            }
        return dp[0][n-1];
    }

    /** A19: bit manipulation — isolate lowest set bit (x &amp; -x). */
    public static int lowestSetBit(int n) { return n &amp; (-n); }

    /** A20: bit manipulation — clear lowest set bit (x &amp; (x-1)). */
    public static int clearLowestSetBit(int n) { return n &amp; (n - 1); }

    // ===================================================================
    // SECTION 10 — Generic wildcard helper (demonstrates ? extends / super)
    // ===================================================================

    /** Generic sum of a collection of Number using bounded wildcard (? extends Number). */
    public static double sumNumbers(List&lt;? extends Number&gt; numbers) {
        return numbers.stream().mapToDouble(Number::doubleValue).sum();
    }

    /** Generic copy using super wildcard (? super T) — PECS. */
    public static &lt;T&gt; void copy(List&lt;? extends T&gt; src, List&lt;? super T&gt; dst) {
        src.forEach(dst::add);
    }

    // ====================================================================
    // SECTION 11 — GAPS FILLED from dsa-ultimate.md roadmap
    // ====================================================================

    // ---- Stacks &amp; Queues (Q16-Q20) ----
    /** Q16: stack backed by an array. */
    public static class ArrayStack {
        private final int[] a; private int top = 0;
        public ArrayStack(int cap) { a = new int[cap]; }
        public void push(int v) { a[top++] = v; }
        public int pop() { return a[--top]; }
        public int top() { return a[top - 1]; }
        public boolean isEmpty() { return top == 0; }
    }

    /** Q17: min-stack (O(1) push/pop/top/min). */
    public static class MinStack {
        private final Deque&lt;int[]&gt; d = new ArrayDeque&lt;&gt;();
        public void push(int v) { int min = d.isEmpty() ? v : Math.min(v, d.peek()[1]); d.push(new int[]{v, min}); }
        public void pop() { d.pop(); }
        public int top() { return d.peek()[0]; }
        public int getMin() { return d.peek()[1]; }
    }

    /** Q18: circular queue (ring buffer). */
    public static class CircularQueue {
        private final int[] buf; private int head = 0, tail = 0, size = 0;
        public CircularQueue(int cap) { buf = new int[cap]; }
        public boolean enqueue(int v) {
            if (size == buf.length) return false;
            buf[tail] = v; tail = (tail + 1) % buf.length; size++; return true;
        }
        public Integer dequeue() {
            if (size == 0) return null;
            int v = buf[head]; head = (head + 1) % buf.length; size--; return v;
        }
        public boolean isEmpty() { return size == 0; }
    }

    /** Q19: max-stack (O(1) max). */
    public static class MaxStack {
        private final Deque&lt;int[]&gt; d = new ArrayDeque&lt;&gt;();
        public void push(int v) { int mx = d.isEmpty() ? v : Math.max(v, d.peek()[1]); d.push(new int[]{v, mx}); }
        public void pop() { d.pop(); }
        public int top() { return d.peek()[0]; }
        public int getMax() { return d.peek()[1]; }
    }

    /** Q20: queue implemented with two stacks. */
    public static class QueueWithStacks {
        private final Deque&lt;Integer&gt; in = new ArrayDeque&lt;&gt;(), out = new ArrayDeque&lt;&gt;();
        public void enqueue(int v) { in.push(v); }
        public Integer dequeue() {
            if (out.isEmpty()) while (!in.isEmpty()) out.push(in.pop());
            return out.isEmpty() ? null : out.pop();
        }
    }

    // ---- More Arrays (Q5, Q6, Q9) ----
    /** Q5: missing number in 0..n (XOR trick). */
    public static int missingNumber(int[] nums) {
        int x = nums.length;
        for (int i = 0; i &lt; nums.length; i++) x ^= i ^ nums[i];
        return x;
    }

    /** Q6: merge two sorted arrays into one sorted array. */
    public static int[] mergeTwoSorted(int[] a, int[] b) {
        int[] out = new int[a.length + b.length]; int i = 0, j = 0, k = 0;
        while (i &lt; a.length &amp;&amp; j &lt; b.length) out[k++] = a[i] &lt;= b[j] ? a[i++] : b[j++];
        while (i &lt; a.length) out[k++] = a[i++];
        while (j &lt; b.length) out[k++] = b[j++];
        return out;
    }

    /** Q9: remove duplicates from sorted array in place; returns new length. */
    public static int removeDuplicates(int[] nums) {
        if (nums.length == 0) return 0;
        int k = 1;
        for (int i = 1; i &lt; nums.length; i++) if (nums[i] != nums[k - 1]) nums[k++] = nums[i];
        return k;
    }

    // ---- BST / Tree ops (Q22, Q23, Q24, Q26, Q27) ----
    /** Q22: lowest common ancestor in a binary tree. */
    public static TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
        if (root == null || root == p || root == q) return root;
        var left = lowestCommonAncestor(root.left, p, q);
        var right = lowestCommonAncestor(root.right, p, q);
        return left == null ? right : (right == null ? left : root);
    }

    /** Q23: validate BST (inorder must be strictly increasing). */
    public static boolean isValidBST(TreeNode root) {
        Integer[] prev = {null};
        return inorderValid(root, prev);
    }
    private static boolean inorderValid(TreeNode n, Integer[] prev) {
        if (n == null) return true;
        if (!inorderValid(n.left, prev)) return false;
        if (prev[0] != null &amp;&amp; n.val &lt;= prev[0]) return false;
        prev[0] = n.val;
        return inorderValid(n.right, prev);
    }

    /** Q24: serialize a binary tree to a level-order list (null children omitted). */
    public static List&lt;Integer&gt; serializeTree(TreeNode root) {
        var out = new ArrayList&lt;Integer&gt;();
        if (root == null) return out;
        var q = new ArrayDeque&lt;TreeNode&gt;(); q.add(root);
        while (!q.isEmpty()) {
            var cur = q.poll();
            out.add(cur.val);
            if (cur.left != null) q.add(cur.left);
            if (cur.right != null) q.add(cur.right);
        }
        return out;
    }

    /** Q26: diameter of a binary tree (longest path between any two nodes). */
    public static int diameter(TreeNode root) {
        int[] best = {0};
        depthForDiameter(root, best);
        return best[0];
    }
    private static int depthForDiameter(TreeNode n, int[] best) {
        if (n == null) return 0;
        int l = depthForDiameter(n.left, best);
        int r = depthForDiameter(n.right, best);
        best[0] = Math.max(best[0], l + r);
        return 1 + Math.max(l, r);
    }

    /** Q27: mirror a binary tree (in place). */
    public static void mirror(TreeNode n) {
        if (n == null) return;
        var t = n.left; n.left = n.right; n.right = t;
        mirror(n.left); mirror(n.right);
    }

    // ---- Graph extras (Q31, Q32, Q33, Q34, Bellman-Ford, Floyd-Warshall, A*, Flood Fill) ----
    /** Q31: detect cycle in an undirected graph (DFS + parent tracking). */
    public static boolean hasCycleUndirected(int n, int[][] edges) {
        var adj = new ArrayList&lt;List&lt;Integer&gt;&gt;();
        for (int i = 0; i &lt; n; i++) adj.add(new ArrayList&lt;&gt;());
        for (var e : edges) { adj.get(e[0]).add(e[1]); adj.get(e[1]).add(e[0]); }
        var seen = new boolean[n];
        for (int i = 0; i &lt; n; i++)
            if (!seen[i] &amp;&amp; dfsCycle(adj, i, -1, seen)) return true;
        return false;
    }
    private static boolean dfsCycle(List&lt;List&lt;Integer&gt;&gt; adj, int u, int p, boolean[] seen) {
        seen[u] = true;
        for (int v : adj.get(u)) {
            if (!seen[v]) { if (dfsCycle(adj, v, u, seen)) return true; }
            else if (v != p) return true;
        }
        return false;
    }

    /** Q32: check if an undirected graph is bipartite (2-color). */
    public static boolean isBipartite(int n, int[][] edges) {
        var adj = new ArrayList&lt;List&lt;Integer&gt;&gt;();
        for (int i = 0; i &lt; n; i++) adj.add(new ArrayList&lt;&gt;());
        for (var e : edges) { adj.get(e[0]).add(e[1]); adj.get(e[1]).add(e[0]); }
        int[] color = new int[n];
        for (int i = 0; i &lt; n; i++) {
            if (color[i] != 0) continue;
            color[i] = 1; var q = new ArrayDeque&lt;Integer&gt;(); q.add(i);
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

    /** Q33: number of connected components in an undirected graph. */
    public static int connectedComponents(int n, int[][] edges) {
        var uf = new UnionFind(n);
        for (var e : edges) uf.union(e[0], e[1]);
        int count = 0;
        for (int i = 0; i &lt; n; i++) if (uf.find(i) == i) count++;
        return count;
    }

    /** Q34: find bridges in an undirected graph (Tarjan). Returns list of [u,v]. */
    public static List&lt;List&lt;Integer&gt;&gt; findBridges(int n, int[][] edges) {
        var adj = new ArrayList&lt;List&lt;Integer&gt;&gt;();
        for (int i = 0; i &lt; n; i++) adj.add(new ArrayList&lt;&gt;());
        for (var e : edges) { adj.get(e[0]).add(e[1]); adj.get(e[1]).add(e[0]); }
        int[] disc = new int[n], low = new int[n]; int[] time = {0};
        boolean[] visited = new boolean[n];
        var bridges = new ArrayList&lt;List&lt;Integer&gt;&gt;();
        for (int i = 0; i &lt; n; i++)
            if (!visited[i]) tarjan(adj, i, -1, disc, low, time, visited, bridges);
        return bridges;
    }
    private static void tarjan(List&lt;List&lt;Integer&gt;&gt; adj, int u, int p, int[] disc, int[] low,
                               int[] time, boolean[] visited, List&lt;List&lt;Integer&gt;&gt; bridges) {
        visited[u] = true; disc[u] = low[u] = ++time[0];
        for (int v : adj.get(u)) {
            if (v == p) continue;
            if (!visited[v]) {
                tarjan(adj, v, u, disc, low, time, visited, bridges);
                low[u] = Math.min(low[u], low[v]);
                if (low[v] &gt; disc[u]) bridges.add(List.of(u, v));
            } else low[u] = Math.min(low[u], disc[v]);
        }
    }

    /** Bellman-Ford: shortest paths from src; returns dist array or null if negative cycle. */
    public static int[] bellmanFord(int n, int[][] edges, int src) {
        int[] dist = new int[n];
        Arrays.fill(dist, Integer.MAX_VALUE / 2); dist[src] = 0;
        for (int i = 0; i &lt; n - 1; i++)
            for (var e : edges) if (dist[e[0]] + e[2] &lt; dist[e[1]]) dist[e[1]] = dist[e[0]] + e[2];
        for (var e : edges) if (dist[e[0]] + e[2] &lt; dist[e[1]]) return null;
        return dist;
    }

    /** Floyd-Warshall: all-pairs shortest paths (returns n x n matrix). */
    public static int[][] floydWarshall(int n, int[][] edges) {
        int[][] d = new int[n][n];
        for (int i = 0; i &lt; n; i++) Arrays.fill(d[i], Integer.MAX_VALUE / 2);
        for (int i = 0; i &lt; n; i++) d[i][i] = 0;
        for (var e : edges) d[e[0]][e[1]] = e[2];
        for (int k = 0; k &lt; n; k++)
            for (int i = 0; i &lt; n; i++)
                for (int j = 0; j &lt; n; j++)
                    if (d[i][k] + d[k][j] &lt; d[i][j]) d[i][j] = d[i][k] + d[k][j];
        return d;
    }

    /** A* shortest path on a grid using Manhattan heuristic. */
    public static OptionalInt astar(char[][] grid, int[] start, int[] end) {
        int m = grid.length, n = grid[0].length;
        var open = new PriorityQueue&lt;int[]&gt;(Comparator.comparingInt(a -&gt; a[2]));
        open.add(new int[]{start[0], start[1], manhattan(start[0], start[1], end)});
        var g = new HashMap&lt;String, Integer&gt;(); g.put(start[0] + &quot;,&quot; + start[1], 0);
        var seen = new HashSet&lt;String&gt;();
        while (!open.isEmpty()) {
            var cur = open.poll();
            String key = cur[0] + &quot;,&quot; + cur[1];
            if (seen.contains(key)) continue; seen.add(key);
            if (cur[0] == end[0] &amp;&amp; cur[1] == end[1]) return OptionalInt.of(cur[2] - manhattan(cur[0], cur[1], end));
            for (int[] d : new int[][]{{1,0},{-1,0},{0,1},{0,-1}}) {
                int nr = cur[0] + d[0], nc = cur[1] + d[1];
                if (nr &lt; 0 || nc &lt; 0 || nr &gt;= m || nc &gt;= n || grid[nr][nc] == &#x27;#&#x27;) continue;
                int ng = g.get(key) + 1;
                String nk = nr + &quot;,&quot; + nc;
                if (ng &lt; g.getOrDefault(nk, Integer.MAX_VALUE)) {
                    g.put(nk, ng); open.add(new int[]{nr, nc, ng + manhattan(nr, nc, end)});
                }
            }
        }
        return OptionalInt.empty();
    }
    private static int manhattan(int r, int c, int[] end) { return Math.abs(r - end[0]) + Math.abs(c - end[1]); }

    /** Flood Fill (BFS) — replaces target color with new color, returns the grid. */
    public static int[][] floodFill(int[][] image, int sr, int sc, int color) {
        int target = image[sr][sc];
        if (target == color) return image;
        var q = new ArrayDeque&lt;int[]&gt;(); q.add(new int[]{sr, sc});
        while (!q.isEmpty()) {
            var p = q.poll();
            if (image[p[0]][p[1]] != target) continue;
            image[p[0]][p[1]] = color;
            for (int[] d : new int[][]{{1,0},{-1,0},{0,1},{0,-1}}) {
                int nr = p[0] + d[0], nc = p[1] + d[1];
                if (nr &gt;= 0 &amp;&amp; nc &gt;= 0 &amp;&amp; nr &lt; image.length &amp;&amp; nc &lt; image[0].length &amp;&amp; image[nr][nc] == target)
                    q.add(new int[]{nr, nc});
            }
        }
        return image;
    }

    // ---- Search extras (Q38 interpolation, Q39 quickselect, Q40 inversions) ----
    /** Q38: interpolation search (works well on uniformly distributed sorted data). */
    public static int interpolationSearch(int[] a, int key) {
        int lo = 0, hi = a.length - 1;
        while (lo &lt;= hi &amp;&amp; key &gt;= a[lo] &amp;&amp; key &lt;= a[hi]) {
            if (lo == hi) return a[lo] == key ? lo : -1;
            int pos = lo + (key - a[lo]) * (hi - lo) / (a[hi] - a[lo]);
            if (a[pos] == key) return pos;
            if (a[pos] &lt; key) lo = pos + 1; else hi = pos - 1;
        }
        return -1;
    }

    /** Q39: kth smallest element (quickselect, average O(n)). */
    public static int kthSmallest(int[] a, int k) {
        var list = Arrays.stream(a).boxed().collect(Collectors.toList());
        return quickselect(list, k - 1);
    }
    private static int quickselect(List&lt;Integer&gt; l, int k) {
        if (l.size() == 1) return l.get(0);
        int pivot = l.get(l.size() / 2);
        var lo = new ArrayList&lt;Integer&gt;();
        var hi = new ArrayList&lt;Integer&gt;();
        var eq = new ArrayList&lt;Integer&gt;();
        for (int x : l) { if (x &lt; pivot) lo.add(x); else if (x &gt; pivot) hi.add(x); else eq.add(x); }
        if (k &lt; lo.size()) return quickselect(lo, k);
        if (k &lt; lo.size() + eq.size()) return pivot;
        return quickselect(hi, k - lo.size() - eq.size());
    }

    /** Q40: count inversions in an array (merge-sort based, O(n log n)). */
    public static int countInversions(int[] a) {
        return mergeSortCount(a, 0, a.length - 1, new int[a.length]);
    }
    private static int mergeSortCount(int[] a, int l, int r, int[] tmp) {
        if (l &gt;= r) return 0;
        int mid = (l + r) / 2;
        int cnt = mergeSortCount(a, l, mid, tmp) + mergeSortCount(a, mid + 1, r, tmp);
        int i = l, j = mid + 1, k = l;
        while (i &lt;= mid &amp;&amp; j &lt;= r) {
            if (a[i] &lt;= a[j]) tmp[k++] = a[i++];
            else { tmp[k++] = a[j++]; cnt += mid - i + 1; }
        }
        while (i &lt;= mid) tmp[k++] = a[i++];
        while (j &lt;= r) tmp[k++] = a[j++];
        for (int x = l; x &lt;= r; x++) a[x] = tmp[x];
        return cnt;
    }

    // ---- More sorts (selection, insertion) ----
    /** A21: selection sort. */
    public static void selectionSort(int[] a) {
        for (int i = 0; i &lt; a.length - 1; i++) {
            int min = i;
            for (int j = i + 1; j &lt; a.length; j++) if (a[j] &lt; a[min]) min = j;
            int t = a[i]; a[i] = a[min]; a[min] = t;
        }
    }

    /** A22: insertion sort. */
    public static void insertionSort(int[] a) {
        for (int i = 1; i &lt; a.length; i++) {
            int key = a[i], j = i - 1;
            while (j &gt;= 0 &amp;&amp; a[j] &gt; key) { a[j + 1] = a[j]; j--; }
            a[j + 1] = key;
        }
    }

    // ---- Number theory (LCM, Euler&#x27;s totient) ----
    /** A23: least common multiple via GCD (long-safe). */
    public static long lcm(long a, long b) { return a / gcd((int) a, (int) b) * b; }

    /** A24: Euler&#x27;s totient function φ(n). */
    public static int eulerTotient(int n) {
        int result = n;
        for (int p = 2; p * p &lt;= n; p++) {
            if (n % p == 0) { while (n % p == 0) n /= p; result -= result / p; }
        }
        if (n &gt; 1) result -= result / n;
        return result;
    }

    // ---- String algorithms (KMP, Rabin-Karp, Trie) ----
    /** A25: KMP substring search — returns first index or -1. */
    public static int kmpSearch(String text, String pat) {
        int n = text.length(), m = pat.length();
        int[] lps = new int[m];
        for (int i = 1, len = 0; i &lt; m; ) {
            if (pat.charAt(i) == pat.charAt(len)) lps[i++] = ++len;
            else if (len != 0) len = lps[len - 1]; else i++;
        }
        for (int i = 0, j = 0; i &lt; n; ) {
            if (text.charAt(i) == pat.charAt(j)) { i++; j++; if (j == m) return i - m; }
            else if (j != 0) j = lps[j - 1]; else i++;
        }
        return -1;
    }

    /** A26: Rabin-Karp substring search (rolling hash, base 31, mod 1e9+7). */
    public static int rabinKarp(String text, String pat) {
        final int B = 31, MOD = 1_000_000_007;
        long ph = 0, pw = 1;
        for (char c : pat.toCharArray()) { ph = (ph * B + c) % MOD; pw = (pw * B) % MOD; }
        long th = 0;
        for (int i = 0; i &lt; text.length(); i++) {
            th = (th * B + text.charAt(i)) % MOD;
            if (i &gt;= pat.length()) th = (th - pw * text.charAt(i - pat.length()) % MOD + MOD) % MOD;
            if (i &gt;= pat.length() - 1 &amp;&amp; th == ph &amp;&amp; text.substring(i - pat.length() + 1, i + 1).equals(pat))
                return i - pat.length() + 1;
        }
        return -1;
    }

    /** A27: Trie (prefix tree) for autocomplete-style insert/search. */
    public static class Trie {
        private static class Node { Map&lt;Character, Node&gt; ch = new HashMap&lt;&gt;(); boolean end = false; }
        private final Node root = new Node();
        public void insert(String w) {
            Node cur = root;
            for (char c : w.toCharArray()) cur = cur.ch.computeIfAbsent(c, k -&gt; new Node());
            cur.end = true;
        }
        public boolean search(String w) {
            Node cur = root;
            for (char c : w.toCharArray()) { cur = cur.ch.get(c); if (cur == null) return false; }
            return cur.end;
        }
        public boolean startsWith(String pre) {
            Node cur = root;
            for (char c : pre.toCharArray()) { cur = cur.ch.get(c); if (cur == null) return false; }
            return true;
        }
    }

    // ---- Backtracking (subsets, permutations, N-queens) ----
    /** A28: all subsets (power set) via backtracking. */
    public static List&lt;List&lt;Integer&gt;&gt; subsets(int[] nums) {
        var res = new ArrayList&lt;List&lt;Integer&gt;&gt;(); var cur = new ArrayList&lt;Integer&gt;();
        backtrackSubsets(nums, 0, cur, res);
        return res;
    }
    private static void backtrackSubsets(int[] nums, int i, List&lt;Integer&gt; cur, List&lt;List&lt;Integer&gt;&gt; res) {
        if (i == nums.length) { res.add(new ArrayList&lt;&gt;(cur)); return; }
        cur.add(nums[i]); backtrackSubsets(nums, i + 1, cur, res); cur.remove(cur.size() - 1);
        backtrackSubsets(nums, i + 1, cur, res);
    }

    /** A29: all permutations via backtracking. */
    public static List&lt;List&lt;Integer&gt;&gt; permutations(int[] nums) {
        var res = new ArrayList&lt;List&lt;Integer&gt;&gt;();
        var used = new boolean[nums.length];
        backtrackPerm(nums, new ArrayList&lt;&gt;(), used, res);
        return res;
    }
    private static void backtrackPerm(int[] nums, List&lt;Integer&gt; cur, boolean[] used, List&lt;List&lt;Integer&gt;&gt; res) {
        if (cur.size() == nums.length) { res.add(new ArrayList&lt;&gt;(cur)); return; }
        for (int i = 0; i &lt; nums.length; i++) {
            if (used[i]) continue;
            used[i] = true; cur.add(nums[i]); backtrackPerm(nums, cur, used, res); cur.remove(cur.size() - 1); used[i] = false;
        }
    }

    /** A30: N-queens — number of valid placements on an n x n board. */
    public static int nQueens(int n) {
        int[] cols = new int[n]; int[] count = {0};
        placeQueens(n, 0, cols, new boolean[n], new boolean[2 * n], new boolean[2 * n], count);
        return count[0];
    }
    private static void placeQueens(int n, int r, int[] cols, boolean[] usedC, boolean[] diag1, boolean[] diag2, int[] count) {
        if (r == n) { count[0]++; return; }
        for (int c = 0; c &lt; n; c++) {
            if (usedC[c] || diag1[r + c] || diag2[r - c + n]) continue;
            cols[r] = c; usedC[c] = diag1[r + c] = diag2[r - c + n] = true;
            placeQueens(n, r + 1, cols, usedC, diag1, diag2, count);
            usedC[c] = diag1[r + c] = diag2[r - c + n] = false;
        }
    }

    // ---- Segment Tree (point update, range sum query) ----
    /** A31: segment tree for range-sum + point update. */
    public static class SegmentTree {
        private final int[] tree; private final int n;
        public SegmentTree(int[] a) {
            n = a.length; tree = new int[4 * n]; build(a, 1, 0, n - 1);
        }
        private void build(int[] a, int node, int l, int r) {
            if (l == r) { tree[node] = a[l]; return; }
            int m = (l + r) / 2;
            build(a, 2 * node, l, m); build(a, 2 * node + 1, m + 1, r);
            tree[node] = tree[2 * node] + tree[2 * node + 1];
        }
        public void update(int idx, int val) { update(1, 0, n - 1, idx, val); }
        private void update(int node, int l, int r, int idx, int val) {
            if (l == r) { tree[node] = val; return; }
            int m = (l + r) / 2;
            if (idx &lt;= m) update(2 * node, l, m, idx, val); else update(2 * node + 1, m + 1, r, idx, val);
            tree[node] = tree[2 * node] + tree[2 * node + 1];
        }
        public int query(int ql, int qr) { return query(1, 0, n - 1, ql, qr); }
        private int query(int node, int l, int r, int ql, int qr) {
            if (ql &gt; r || qr &lt; l) return 0;
            if (ql &lt;= l &amp;&amp; r &lt;= qr) return tree[node];
            int m = (l + r) / 2;
            return query(2 * node, l, m, ql, qr) + query(2 * node + 1, m + 1, r, ql, qr);
        }
    }
}</code></pre></td><td colspan="2"><pre><code class="language-java">assertTrue(Algorithms.isValidParentheses(&quot;()[]{}&quot;));
 assertFalse(Algorithms.isValidParentheses(&quot;(]&quot;));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S06_ValidParentheses.gif" alt="S06_ValidParentheses" width="100%"></td></tr>
</table>


### Trees


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Trees</strong><br><code>s04_max_depth</code></td>
<td>—</td>
<td>Q23 maxDepth</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static class TreeNode {
        int val; TreeNode left, right;
        TreeNode(int v) { this.val = v; }</code></pre></td><td colspan="2"><pre><code class="language-java">Algorithms.TreeNode root = new Algorithms.TreeNode(1);
 root.left = new Algorithms.TreeNode(2); root.right = new Algorithms.TreeNode(3);
 root.left.left = new Algorithms.TreeNode(4);
 assertEquals(3, Algorithms.maxDepth(root));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S04_MaxDepthBinaryTree.gif" alt="S04_MaxDepthBinaryTree" width="100%"></td></tr>
</table>


### UnionFind


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>UnionFind</strong><br><code>s10_union_find</code></td>
<td>—</td>
<td>A7 unionFind</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static final class UnionFind {
        private final int[] parent, rank;
        public UnionFind(int n) { parent = new int[n]; rank = new int[n]; for (int i = 0; i &lt; n; i++) parent[i] = i; }</code></pre></td><td colspan="2"><pre><code class="language-java">var uf = new Algorithms.UnionFind(4);
 assertTrue(uf.union(0,1)); assertTrue(uf.union(1,2));
 assertFalse(uf.union(0,2)); // already connected
 assertEquals(0, uf.find(2));</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/S10_UnionFind.gif" alt="S10_UnionFind" width="100%"></td></tr>
</table>


## Graph Extras


### Graphs


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Graphs</strong><br><code>flood_fill</code></td>
<td>—</td>
<td>floodFill</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int[][] floodFill(int[][] image, int sr, int sc, int color) {
        int target = image[sr][sc];
        if (target == color) return image;
        var q = new ArrayDeque&lt;int[]&gt;(); q.add(new int[]{sr, sc});
        while (!q.isEmpty()) {
            var p = q.poll();
            if (image[p[0]][p[1]] != target) continue;
            image[p[0]][p[1]] = color;
            for (int[] d : new int[][]{{1,0},{-1,0},{0,1},{0,-1}}) {
                int nr = p[0] + d[0], nc = p[1] + d[1];
                if (nr &gt;= 0 &amp;&amp; nc &gt;= 0 &amp;&amp; nr &lt; image.length &amp;&amp; nc &lt; image[0].length &amp;&amp; image[nr][nc] == target)
                    q.add(new int[]{nr, nc});
            }
        }
        return image;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">int[][] img = {{1,1,1},{1,1,0},{1,0,1}};
 int[][] out = Algorithms.floodFill(img, 1, 1, 2);
 assertEquals(2, out[0][0]); assertEquals(0, out[1][2]);</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/FloodFill.gif" alt="FloodFill" width="100%"></td></tr>
</table>


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Graphs</strong><br><code>floyd_warshall</code></td>
<td>—</td>
<td>floydWarshall</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int[][] floydWarshall(int n, int[][] edges) {
        int[][] d = new int[n][n];
        for (int i = 0; i &lt; n; i++) Arrays.fill(d[i], Integer.MAX_VALUE / 2);
        for (int i = 0; i &lt; n; i++) d[i][i] = 0;
        for (var e : edges) d[e[0]][e[1]] = e[2];
        for (int k = 0; k &lt; n; k++)
            for (int i = 0; i &lt; n; i++)
                for (int j = 0; j &lt; n; j++)
                    if (d[i][k] + d[k][j] &lt; d[i][j]) d[i][j] = d[i][k] + d[k][j];
        return d;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">int[][] e = {{0,1,4},{0,2,1},{2,1,2},{1,3,1},{2,3,5}};
 int[][] d = Algorithms.floydWarshall(4, e);
 assertEquals(4, d[0][3]);</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/FloydWarshall.gif" alt="FloydWarshall" width="100%"></td></tr>
</table>


## Graph Extras


### Graphs


<table>
<tr><th>Topic</th><th>Diagram</th><th>Question solved</th></tr>
<tr><td><strong>Graphs</strong><br><code>bellman_ford</code></td>
<td>—</td>
<td>bellmanFord</td></tr>
<tr><th>Function(s) used</th><th colspan="2">Unit test (JUnit 5)</th></tr>
<tr><td><pre><code class="language-java">public static int[] bellmanFord(int n, int[][] edges, int src) {
        int[] dist = new int[n];
        Arrays.fill(dist, Integer.MAX_VALUE / 2); dist[src] = 0;
        for (int i = 0; i &lt; n - 1; i++)
            for (var e : edges) if (dist[e[0]] + e[2] &lt; dist[e[1]]) dist[e[1]] = dist[e[0]] + e[2];
        for (var e : edges) if (dist[e[0]] + e[2] &lt; dist[e[1]]) return null;
        return dist;
    }</code></pre></td><td colspan="2"><pre><code class="language-java">int[][] e = {{0,1,4},{0,2,1},{2,1,2},{1,3,1},{2,3,5}};
 int[] d = Algorithms.bellmanFord(4, e, 0);
 assertArrayEquals(new int[]{0,3,1,4}, d);</code></pre></td></tr>
<tr><td colspan="3" align="center"><img src="explainer_videos/gifs/BellmanFord.gif" alt="BellmanFord" width="100%"></td></tr>
</table>


---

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

![coverage map](docs/diagrams/algorithm-category-flow.png)

---

---

## 🚀 Quick start (clone → run → test)

```bash
git clone https://github.com/dbillion/dsa-java-gradleqa.git
cd dsa-java-gradleqa

export JAVA_HOME="$HOME/.sdkman/candidates/java/17.0.12-graal"
export PATH="$JAVA_HOME/bin:$PATH"

./gradlew test          # 96 JUnit tests, all green
```

Run a single algorithm from `main()` if you add one, or just trust the test suite — each `@Test`
is named after its question/algorithm (e.g. `Q3_twoSum`, `A4_heapSort`).

---

---

## 🧪 Testing

```bash
./gradlew test
```

- **96 tests**, all passing. Every `@Test` is named `<Q|A><n>_<topic>` so a failure maps straight to
  a question or algorithm.
- Tests assert real invariants (e.g. `twoSum` returns the right indices, `heapSort` yields ascending
  order, `kthSmallest` of `[7,10,4,3,20,15]` k=3 is `7`, `countInversions` of `[2,4,1,3,5]` is `3`).


---

## 🗂️ Layout

```
dsa-java-gradleqa/
├── build.gradle
├── settings.gradle
├── gradle/wrapper/            # Gradle 8.2.1 (Java 17)
├── scripts/gen_qa_diagrams.py # emits one mermaid .mmd per test method
├── docs/diagrams/             # 90 per-method PNGs + 8 overview PNGs + .mmd sources
└── src/
    ├── main/java/dsa/Algorithms.java   # all Q + A methods
    └── test/java/dsa/AlgorithmsTest.java # 96 JUnit tests (named per method)
```

---

## 🔧 Tech & conventions
- **Java 17** (sdkman `17.0.12-graal`) · **Gradle 8.2.1** · **JUnit 5.9.1**
- Modern Java: `record` (e.g. `Result`, `Subarray`), `sealed` where useful, `var`, Stream API
  (`groupAnagrams`, `sumNumbers`), generics + wildcards, `Optional`, pattern-matching `switch`.
- Diagrams: generated with Mermaid CLI (`mmdc`) → **PNG only** (no SVG), one per question/algorithm.
- Regenerate diagrams anytime: `python3 scripts/gen_qa_diagrams.py && mmdc -i docs/diagrams/<m>.mmd -o docs/diagrams/<m>.png -t neutral`
