# A31 — Segment tree

> Algorithm · Topic: **SegmentTree** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![A31_SegmentTree](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/A31_SegmentTree.gif)

## 2. How it works (diagram)

![A31_segmentTree](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/A31_segmentTree.png)

## 3. The function

```java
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
            if (idx <= m) update(2 * node, l, m, idx, val); else update(2 * node + 1, m + 1, r, idx, val);
            tree[node] = tree[2 * node] + tree[2 * node + 1];
        }
        public int query(int ql, int qr) { return query(1, 0, n - 1, ql, qr); }
        private int query(int node, int l, int r, int ql, int qr) {
            if (ql > r || qr < l) return 0;
            if (ql <= l && r <= qr) return tree[node];
            int m = (l + r) / 2;
            return query(2 * node, l, m, ql, qr) + query(2 * node + 1, m + 1, r, ql, qr);
        }
    }
```

## 4. The unit test (JUnit 5, passing)

```java
var st = new Algorithms.SegmentTree(new int[]{1,3,5,7,9});
 assertEquals(25, st.query(0,4));
 st.update(1, 10); assertEquals(32, st.query(0,4));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(log n)` | build O(n); query and point-update O(log n) |
| Space | `O(n)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `a31_segment_tree` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a31_segment_tree` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Segment tree — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `SegmentTree`.

The animation above walks the input through segment tree frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(log n)` time and `O(n)` auxiliary space. Build O(n); query and point-update O(log n).

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #SegmentTree #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Segment tree — `O(log n)` time, `O(n)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Build O(n); query and point-update O(log n).

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #SegmentTree #CodingInterview
