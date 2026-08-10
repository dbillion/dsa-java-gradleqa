#!/usr/bin/env python3
"""Build 83 per-algorithm LinkedIn markdown files (article + post).

Each file:  GIF -> mermaid PNG -> function code -> test code -> complexity table
            -> LinkedIn article body -> LinkedIn post (short).
Sources are REAL repo artifacts (README blocks, gifs/, docs/diagrams/).
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "linkedin")
DIAG = os.path.join(ROOT, "docs", "diagrams")
GIFDIR = os.path.join(ROOT, "explainer_videos", "gifs")
RAW = "https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main"

# gif base -> diagram png base, for records whose README block had no PNG
PNG_FIX = {
    "Q10_LongestSubstring": "Q10_lengthOfLongestSubstring",
    "S06_ValidParentheses": "Q13_isValidParentheses",
    "S01_BinarySearch": "Q15_binarySearch",
    "S07_ReverseLinkedList": "Q19_reverseList",
    "S04_MaxDepthBinaryTree": "Q23_maxDepth",
    "S13_NumIslands": "Q26_numIslands",
    "S14_Dijkstra": "Q29_dijkstra",
    "S05_Fibonacci": "Q31_fib",
    "S15_CycleUndirected": "Q31_cycleUndirected",
    "S16_Bipartite": "Q32_bipartite",
    "S17_ConnectedComponents": "Q33_connectedComponents",
    "S18_Bridges": "Q34_bridges",
    "Q39_KthSmallest": "Q39_kthSmallEst",
    "S02_MergeSort": "A2_mergeSort",
    "S03_BFS": "A5_bfs",
    "S09_DFS": "A6_dfs",
    "S10_UnionFind": "A7_unionFind",
    "S08_SieveOfEratosthenes": "A8_sieve",
    "S12_TopoSort": "A12_topoSort",
    "S11_Kruskal": "A13_kruskal",
    "Astar": "G_astar",
    "BellmanFord": "G_bellmanFord",
    "FloodFill": "G_floodFill",
    "FloydWarshall": "G_floydWarshall",
}

# gif base -> (time, space, note). Standard asymptotics for the tested impl.
CX = {
    "Q01_MaxSumSubarray": ("O(n)", "O(1)", "Kadane single pass; O(k) only for the returned slice copy"),
    "Q02_AllPalindromicSubstrings": ("O(n^2)", "O(n^2)", "expand-around-centre; output itself can hold O(n^2) substrings"),
    "Q03_TwoSum": ("O(n)", "O(n)", "one hash map pass storing complements"),
    "Q04_KadaneViaPrefixSums": ("O(n)", "O(1)", "running prefix minus running minimum prefix"),
    "Q05_MissingNumber": ("O(n)", "O(1)", "Gauss sum / XOR trick, no extra structure"),
    "Q06_GroupAnagrams": ("O(n * k log k)", "O(n * k)", "n words of length k, each sorted into a bucket key"),
    "Q06_MergeTwoSorted": ("O(n + m)", "O(n + m)", "two pointers over both arrays into a new array"),
    "Q07_MaxArea": ("O(n)", "O(1)", "two pointers converging from both ends"),
    "Q08_FirstUniqueChar": ("O(n)", "O(1)", "frequency table bounded by the alphabet size"),
    "Q09_ThreeSum": ("O(n^2)", "O(n)", "sort then two-pointer sweep per anchor"),
    "Q09_RemoveDuplicates": ("O(n)", "O(1)", "in-place write pointer, no allocation"),
    "Q10_LongestSubstring": ("O(n)", "O(1)", "sliding window with a bounded-alphabet last-seen table"),
    "Q11_IsPalindrome": ("O(n)", "O(1)", "single scan after normalisation (O(n) if the clean copy counts)"),
    "Q12_LongestCommonPrefix": ("O(n * m)", "O(1)", "vertical scan across n strings of prefix length m"),
    "S06_ValidParentheses": ("O(n)", "O(n)", "stack depth is worst-case the whole input"),
    "Q14_RunLengthEncode": ("O(n)", "O(n)", "single pass building the encoded output"),
    "S01_BinarySearch": ("O(log n)", "O(1)", "iterative halving, no recursion stack"),
    "Q16_ArrayStack": ("O(1) amortised", "O(n)", "array-backed push/pop; O(n) on resize, amortised O(1)"),
    "Q16_SearchRotated": ("O(log n)", "O(1)", "modified binary search picking the sorted half"),
    "Q17_FirstBadVersion": ("O(log n)", "O(1)", "binary search on the predicate boundary"),
    "Q17_MinStack": ("O(1)", "O(n)", "auxiliary min stack keeps every op constant time"),
    "Q18_CircularQueue": ("O(1)", "O(n)", "head/tail modular indices over a fixed buffer"),
    "Q18_MedianOfSorted": ("O(log(min(n,m)))", "O(1)", "binary search on the shorter array's partition"),
    "Q19_MaxStack": ("O(1)", "O(n)", "auxiliary max stack mirrors the main stack"),
    "S07_ReverseLinkedList": ("O(n)", "O(1)", "iterative pointer rewiring, no extra nodes"),
    "Q20_HasCycle": ("O(n)", "O(1)", "Floyd tortoise-and-hare pointers"),
    "Q20_QueueWithStacks": ("O(1) amortised", "O(n)", "each element moves between the two stacks at most once"),
    "Q21_MergeTwoLists": ("O(n + m)", "O(1)", "splice existing nodes, no new allocation"),
    "Q22_Lca": ("O(n)", "O(h)", "single recursive descent; h is the tree height"),
    "Q22_RemoveNthFromEnd": ("O(n)", "O(1)", "gap of n between two pointers, one pass"),
    "Q23_IsValidBST": ("O(n)", "O(h)", "bounded recursion carrying (min, max) limits"),
    "S04_MaxDepthBinaryTree": ("O(n)", "O(h)", "visits every node once; stack is the height"),
    "Q24_Inorder": ("O(n)", "O(h)", "recursion stack proportional to the height"),
    "Q24_SerializeTree": ("O(n)", "O(n)", "each node emitted and re-read exactly once"),
    "Q25_IsSameTree": ("O(n)", "O(h)", "lockstep recursion, stops at the first mismatch"),
    "Q26_Diameter": ("O(n)", "O(h)", "post-order height computation with a running best"),
    "S13_NumIslands": ("O(r * c)", "O(r * c)", "flood fill each cell once; worst-case stack is the grid"),
    "Q27_CloneGraph": ("O(V + E)", "O(V)", "DFS with an original -> copy map"),
    "Q27_Mirror": ("O(n)", "O(h)", "swap children on the way down"),
    "Q28_CanFinish": ("O(V + E)", "O(V + E)", "Kahn topological sort over the prerequisite graph"),
    "S14_Dijkstra": ("O((V + E) log V)", "O(V)", "binary-heap priority queue relaxation"),
    "Q30_ShortestPath": ("O(V + E)", "O(V)", "BFS layering is optimal on unweighted graphs"),
    "S05_Fibonacci": ("O(n)", "O(1)", "iterative rolling pair, no memo table"),
    "S15_CycleUndirected": ("O(V + E)", "O(V)", "DFS tracking the parent edge"),
    "Q32_ClimbStairs": ("O(n)", "O(1)", "rolling two-variable DP"),
    "S16_Bipartite": ("O(V + E)", "O(V)", "BFS 2-colouring"),
    "Q33_CoinChange": ("O(n * amount)", "O(amount)", "bottom-up unbounded knapsack table"),
    "S17_ConnectedComponents": ("O(V + E)", "O(V)", "one traversal per unvisited root"),
    "S18_Bridges": ("O(V + E)", "O(V)", "Tarjan low-link DFS"),
    "Q35_EditDistance": ("O(n * m)", "O(min(n, m))", "Levenshtein DP, rolling row"),
    "Q36_Knapsack": ("O(n * W)", "O(W)", "0/1 knapsack with reverse-iterated 1-D table"),
    "Q38_InterpolationSearch": ("O(log log n) avg", "O(1)", "O(n) worst case on skewed distributions"),
    "Q39_KthSmallest": ("O(n) avg", "O(1)", "Quickselect; O(n^2) adversarial worst case"),
    "Q40_CountInversions": ("O(n log n)", "O(n)", "merge sort counting cross-pair inversions"),
    "A01_BubbleSort": ("O(n^2)", "O(1)", "O(n) best case with an early-exit swap flag"),
    "S02_MergeSort": ("O(n log n)", "O(n)", "stable; needs the auxiliary merge buffer"),
    "A03_QuickSort": ("O(n log n) avg", "O(log n)", "O(n^2) worst case; stack is the recursion depth"),
    "A04_HeapSort": ("O(n log n)", "O(1)", "in-place sift-down, not stable"),
    "S03_BFS": ("O(V + E)", "O(V)", "queue holds at most one frontier"),
    "S09_DFS": ("O(V + E)", "O(V)", "explicit stack / recursion depth"),
    "S10_UnionFind": ("O(alpha(n))", "O(n)", "near-constant per op with path compression + union by rank"),
    "S08_SieveOfEratosthenes": ("O(n log log n)", "O(n)", "boolean sieve over the full range"),
    "A11_SlidingWindowMax": ("O(n)", "O(k)", "monotonic deque; each index enters and leaves once"),
    "S12_TopoSort": ("O(V + E)", "O(V)", "Kahn in-degree queue"),
    "S11_Kruskal": ("O(E log E)", "O(V)", "edge sort dominates; union-find for cycle checks"),
    "A15_Lcs": ("O(n * m)", "O(n * m)", "classic DP grid (rollable to O(min(n,m)))"),
    "A16_LevelOrder": ("O(n)", "O(w)", "w is the maximum tree width"),
    "A17_Prim": ("O(E log V)", "O(V)", "lazy heap MST growth"),
    "A18_MatrixChain": ("O(n^3)", "O(n^2)", "interval DP over all split points"),
    "A21_SelectionSort": ("O(n^2)", "O(1)", "always n^2 comparisons; minimal writes (n swaps)"),
    "A22_InsertionSort": ("O(n^2)", "O(1)", "O(n) on nearly-sorted input; stable"),
    "A25_Kmp": ("O(n + m)", "O(m)", "prefix-function table avoids backtracking"),
    "A26_RabinKarp": ("O(n + m) avg", "O(1)", "rolling hash; O(n * m) on hash collisions"),
    "A27_Trie": ("O(L)", "O(ALPHA * N)", "per-op cost is the key length L"),
    "A28_Subsets": ("O(n * 2^n)", "O(n * 2^n)", "output size dominates"),
    "A29_Permutations": ("O(n * n!)", "O(n * n!)", "output size dominates"),
    "A30_NQueens": ("O(n!)", "O(n^2)", "backtracking with column/diagonal pruning"),
    "A31_SegmentTree": ("O(log n)", "O(n)", "build O(n); query and point-update O(log n)"),
    "Astar": ("O(E log V)", "O(V)", "Dijkstra plus an admissible heuristic; optimal if consistent"),
    "BellmanFord": ("O(V * E)", "O(V)", "handles negative weights, detects negative cycles"),
    "FloodFill": ("O(r * c)", "O(r * c)", "each cell repainted at most once"),
    "FloydWarshall": ("O(V^3)", "O(V^2)", "all-pairs shortest paths, dense-friendly"),
}

# gif base -> mermaid source for the 4 graph extras lacking a diagram
NEW_MMD = {
    "G_astar": 'flowchart TD\n  A["Start node"] --> B["push start, f = g + h"]\n  B --> C{"open set empty?"}\n  C -- yes --> D["no path"]\n  C -- no --> E["pop lowest f"]\n  E --> F{"is goal?"}\n  F -- yes --> G["reconstruct path"]\n  F -- no --> H["relax neighbours\\ng_new = g + w"]\n  H --> I{"g_new < g[nb]?"}\n  I -- yes --> J["update g, f = g + h(nb)\\npush nb"]\n  I -- no --> C\n  J --> C\n',
    "G_bellmanFord": 'flowchart TD\n  A["dist[src] = 0, rest = INF"] --> B["repeat V-1 times"]\n  B --> C["for every edge (u,v,w)"]\n  C --> D{"dist[u] + w < dist[v]?"}\n  D -- yes --> E["dist[v] = dist[u] + w"]\n  D -- no --> C\n  E --> C\n  B --> F["one extra pass"]\n  F --> G{"any edge still relaxes?"}\n  G -- yes --> H["negative cycle"]\n  G -- no --> I["shortest distances"]\n',
    "G_floodFill": 'flowchart TD\n  A["start (r,c), oldColor"] --> B{"in bounds?"}\n  B -- no --> C["return"]\n  B -- yes --> D{"grid[r][c] == oldColor?"}\n  D -- no --> C\n  D -- yes --> E["paint newColor"]\n  E --> F["recurse up / down / left / right"]\n  F --> B\n',
    "G_floydWarshall": 'flowchart TD\n  A["dist = adjacency matrix"] --> B["for k in 0..V-1"]\n  B --> C["for i in 0..V-1"]\n  C --> D["for j in 0..V-1"]\n  D --> E{"dist[i][k] + dist[k][j] < dist[i][j]?"}\n  E -- yes --> F["dist[i][j] = dist[i][k] + dist[k][j]"]\n  E -- no --> D\n  F --> D\n  B --> G["all-pairs shortest paths"]\n',
}

CAT = {"Q": "Interview Question", "A": "Algorithm", "S": "Core Algorithm", "G": "Graph Extra"}


def clean_title(t):
    t = t.replace("&quot;", '"').replace("&#x27;", "'").replace("&amp;", "&")
    return t.strip()


def parse_readme():
    txt = open(os.path.join(ROOT, "README.md")).read()
    out = []
    for part in re.split(r"^### ", txt, flags=re.M)[1:]:
        gif = re.search(r"gifs/([A-Za-z0-9_]+)\.gif", part)
        if not gif:
            continue
        png = re.search(r"docs/diagrams/([A-Za-z0-9_]+)\.png", part)
        meta = re.search(r"<strong>(.*?)</strong><br><code>(.*?)</code>", part)
        # The README labels its blocks. Split on those labels instead of
        # assuming block order -- 23 entries have ONLY a test block.
        fsec = re.search(
            r"\*\*Function \(Algorithms\.java\):\*\*(.*?)(?=\*\*Unit test|\*\*Optimised vs|\Z)",
            part, re.S)
        tsec = re.search(
            r"\*\*Unit test \(JUnit 5\):\*\*(.*?)(?=\*\*Optimised vs|\Z)", part, re.S)

        def first_block(sec):
            if not sec:
                return ""
            m = re.search(r"```java\n(.*?)```", sec.group(1), re.S)
            return m.group(1).strip() if m else ""

        codes = [first_block(fsec), first_block(tsec)]
        rows = re.findall(r"\|\s\*\*(Optimised version \(tested\)|Modern rewrite \(Java 25 LTS\)|Gains)\*\*\s\|\s(.*?)\s\|", part)
        out.append({
            "title": clean_title(part.split("\n")[0]),
            "gif": gif.group(1),
            "png": png.group(1) if png else None,
            "topic": meta.group(1).replace("_", " ") if meta else "Misc",
            "scene": meta.group(2) if meta else "",
            "func": codes[0] or (extract_source(codes[1]) or ""),
            "test": codes[1],
            "notes": {k: v for k, v in rows},
        })
    return out


def render_missing_diagrams():
    made = []
    for name, src in NEW_MMD.items():
        png = os.path.join(DIAG, name + ".png")
        if os.path.exists(png):
            continue
        mmd = os.path.join(DIAG, name + ".mmd")
        open(mmd, "w").write(src)
        rc = os.system(f'mmdc -i "{mmd}" -o "{png}" -b white -w 900 >/dev/null 2>&1')
        made.append((name, rc == 0 and os.path.exists(png)))
    return made


def method_of(func_src):
    m = re.search(r"(?:public|private|static|final|\s)+[\w<>\[\],\s]+?\s(\w+)\s*\(", func_src or "")
    return m.group(1) if m else None


JAVA_SRC = open(os.path.join(ROOT, "src", "main", "java", "dsa", "Algorithms.java")).read()


def brace_block(idx):
    """Return the full declaration+body starting at the line holding idx."""
    b = JAVA_SRC.find("{", idx)
    if b < 0:
        return None
    depth, i = 0, b
    while i < len(JAVA_SRC):
        if JAVA_SRC[i] == "{":
            depth += 1
        elif JAVA_SRC[i] == "}":
            depth -= 1
            if depth == 0:
                start = JAVA_SRC.rfind("\n", 0, idx) + 1
                return JAVA_SRC[start:i + 1].strip()
        i += 1
    return None


def extract_source(test_src):
    """Recover the real Algorithms.java source referenced by a test body."""
    if not test_src:
        return None
    # static class / nested type, e.g. new Algorithms.MinStack()
    m = re.search(r"Algorithms\.([A-Z]\w+)", test_src)
    if m:
        for pat in (rf"class\s+{m.group(1)}\b", rf"record\s+{m.group(1)}\b"):
            k = re.search(pat, JAVA_SRC)
            if k:
                blk = brace_block(k.start())
                if blk:
                    return blk
    # static method, e.g. Algorithms.reverseList(
    m = re.search(r"Algorithms\.([a-z]\w+)\s*\(", test_src)
    if m:
        k = re.search(rf"(public|private|protected)[\w\s<>\[\],?&.]*?\b{m.group(1)}\s*\(", JAVA_SRC)
        if k:
            blk = brace_block(k.start())
            if blk:
                return blk
    return None


def build(rec):
    gif = rec["gif"]
    png = rec["png"] or PNG_FIX.get(gif)
    if png and not os.path.exists(os.path.join(DIAG, png + ".png")):
        png = None
    t, s, note = CX.get(gif, ("—", "—", "see source"))
    cat = CAT.get(gif[0] if gif[0] in "QAS" else "G", "Algorithm")
    title = re.sub(r"^[QASG]\d*\.\s*", "", rec["title"])
    label = rec["title"].split(".")[0]
    method = method_of(rec["func"]) or rec["scene"]
    topic = rec["topic"]

    L = []
    A = L.append
    A(f"# {label} — {title}")
    A("")
    A(f"> {cat} · Topic: **{topic}** · Java 25 LTS · JUnit 5 · Manim CE explainer")
    A("")
    A("---")
    A("")
    A("## 1. Watch it run")
    A("")
    A(f"![{gif}]({RAW}/explainer_videos/gifs/{gif}.gif)")
    A("")
    A("## 2. How it works (diagram)")
    A("")
    if png:
        A(f"![{png}]({RAW}/docs/diagrams/{png}.png)")
    else:
        A("_No diagram generated for this scene._")
    A("")
    A("## 3. The function")
    A("")
    A("```java")
    A(rec["func"] or "// see src/main/java/dsa/Algorithms.java")
    A("```")
    A("")
    A("## 4. The unit test (JUnit 5, passing)")
    A("")
    A("```java")
    A(rec["test"] or "// see src/test/java/dsa/AlgorithmsTest.java")
    A("```")
    A("")
    A("## 5. Complexity")
    A("")
    A("| Measure | Value | Why |")
    A("|---|---|---|")
    A(f"| Time | `{t}` | {note} |")
    A(f"| Space | `{s}` | auxiliary space, excluding the input |")
    A("")
    if rec["notes"]:
        A("## 6. Optimised vs modern Java 25 rewrite")
        A("")
        A("| | Detail |")
        A("|---|---|")
        for k in ("Optimised version (tested)", "Modern rewrite (Java 25 LTS)", "Gains"):
            if k in rec["notes"]:
                A(f"| **{k}** | {rec['notes'][k]} |")
        A("")
    A("---")
    A("")
    A("## LinkedIn article")
    A("")
    A(f"**{title} — in Java, with a test and a video**")
    A("")
    A(f"Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `{method}`.")
    A("")
    A(f"The animation above walks the input through {title.lower()} frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.")
    A("")
    A(f"The implementation runs in `{t}` time and `{s}` auxiliary space. {note[0].upper() + note[1:]}.")
    A("")
    A("The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.")
    A("")
    A(f"Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa")
    A("")
    A(f"#Java #DataStructures #Algorithms #{topic.replace(' ', '').replace('-', '')} #SoftwareEngineering #CodingInterview")
    A("")
    A("---")
    A("")
    A("## LinkedIn post (short)")
    A("")
    A(f"{title} — `{t}` time, `{s}` space.")
    A("")
    A(f"I animated it, implemented it in Java, and wrote the JUnit test that proves it works. {note[0].upper() + note[1:]}.")
    A("")
    A("83 algorithms, same treatment for each: video → diagram → code → test → complexity.")
    A("")
    A("Repo 👇")
    A("https://github.com/dbillion/dsa-java-gradleqa")
    A("")
    A(f"#Java #Algorithms #{topic.replace(' ', '').replace('-', '')} #CodingInterview")
    A("")
    return "\n".join(L)


def main():
    os.makedirs(OUT, exist_ok=True)
    made = render_missing_diagrams()
    for n, ok in made:
        print(f"diagram {n}: {'OK' if ok else 'FAILED'}")
    recs = parse_readme()
    print(f"records parsed: {len(recs)}")
    seen, written, nopng, nocx = {}, [], [], []
    for r in recs:
        name = r["gif"]
        if name in seen:
            seen[name] += 1
            name = f"{name}_{seen[name]}"
        else:
            seen[name] = 1
        path = os.path.join(OUT, f"{name}.md")
        open(path, "w").write(build(r))
        written.append(path)
        if not (r["png"] or PNG_FIX.get(r["gif"])):
            nopng.append(r["gif"])
        if r["gif"] not in CX:
            nocx.append(r["gif"])
    print(f"written: {len(written)} -> {OUT}")
    if nopng:
        print("no diagram:", nopng)
    if nocx:
        print("no complexity entry:", nocx)


if __name__ == "__main__":
    main()
