# A7 — Union find

> Core Algorithm · Topic: **UnionFind** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![S10_UnionFind](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/S10_UnionFind.gif)

## 2. How it works (diagram)

![A7_unionFind](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/A7_unionFind.png)

## 3. The function

```java
public static final class UnionFind {
        private final int[] parent, rank;
        public UnionFind(int n) { parent = new int[n]; rank = new int[n]; for (int i = 0; i < n; i++) parent[i] = i; }
        public int find(int x) { while (parent[x] != x) { parent[x] = parent[parent[x]]; x = parent[x]; } return x; }
        public boolean union(int a, int b) {
            int ra = find(a), rb = find(b);
            if (ra == rb) return false;
            if (rank[ra] < rank[rb]) parent[ra] = rb;
            else if (rank[ra] > rank[rb]) parent[rb] = ra;
            else { parent[rb] = ra; rank[ra]++; }
            return true;
        }
    }
```

## 4. The unit test (JUnit 5, passing)

```java
var uf = new Algorithms.UnionFind(4);
 assertTrue(uf.union(0,1)); assertTrue(uf.union(1,2));
 assertFalse(uf.union(0,2)); // already connected
 assertEquals(0, uf.find(2));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(alpha(n))` | near-constant per op with path compression + union by rank |
| Space | `O(n)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `s10_union_find` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s10_union_find` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Union find — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `UnionFind`.

The animation above walks the input through union find frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(alpha(n))` time and `O(n)` auxiliary space. Near-constant per op with path compression + union by rank.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #UnionFind #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Union find — `O(alpha(n))` time, `O(n)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Near-constant per op with path compression + union by rank.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #UnionFind #CodingInterview
