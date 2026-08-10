# A13 — Kruskal

> Core Algorithm · Topic: **Spanning Topo** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![S11_Kruskal](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/S11_Kruskal.gif)

## 2. How it works (diagram)

![A13_kruskal](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/A13_kruskal.png)

## 3. The function

```java
public static int kruskal(int n, int[][] edges) {
        Arrays.sort(edges, (a, b) -> Integer.compare(a[2], b[2]));
        var uf = new UnionFind(n); int total = 0, count = 0;
        for (var e : edges) if (uf.union(e[0], e[1])) { total += e[2]; count++; }
        return count == n - 1 ? total : -1;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
// MST of triangle 0-1(1),1-2(2),0-2(3) => 1+2=3
 assertEquals(3, Algorithms.kruskal(3, new int[][]{{0,1,1},{1,2,2},{0,2,3}}));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(E log E)` | edge sort dominates; union-find for cycle checks |
| Space | `O(V)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `s11_kruskal` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s11_kruskal` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Kruskal — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `kruskal`.

The animation above walks the input through kruskal frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(E log E)` time and `O(V)` auxiliary space. Edge sort dominates; union-find for cycle checks.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #SpanningTopo #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Kruskal — `O(E log E)` time, `O(V)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Edge sort dominates; union-find for cycle checks.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #SpanningTopo #CodingInterview
