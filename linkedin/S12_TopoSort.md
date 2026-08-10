# A12 — Topo sort

> Core Algorithm · Topic: **Spanning Topo** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![S12_TopoSort](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/S12_TopoSort.gif)

## 2. How it works (diagram)

![A12_topoSort](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/A12_topoSort.png)

## 3. The function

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

## 4. The unit test (JUnit 5, passing)

```java
// 0->1, 0->2, 1->3, 2->3
 assertEquals(List.of(0,1,2,3), Algorithms.topoSort(4, new int[][]{{0,1},{0,2},{1,3},{2,3}}));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(V + E)` | Kahn in-degree queue |
| Space | `O(V)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `s12_topo_sort` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s12_topo_sort` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Topo sort — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `topoSort`.

The animation above walks the input through topo sort frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(V + E)` time and `O(V)` auxiliary space. Kahn in-degree queue.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #SpanningTopo #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Topo sort — `O(V + E)` time, `O(V)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Kahn in-degree queue.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #SpanningTopo #CodingInterview
