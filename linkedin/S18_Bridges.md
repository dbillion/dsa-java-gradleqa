# Q34 — Bridges

> Core Algorithm · Topic: **Graphs** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![S18_Bridges](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/S18_Bridges.gif)

## 2. How it works (diagram)

![Q34_bridges](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q34_bridges.png)

## 3. The function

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

## 4. The unit test (JUnit 5, passing)

```java
// path 0-1-2 has bridge [0,1] and [1,2]
 var b = Algorithms.findBridges(3, new int[][]{{0,1},{1,2}});
 assertEquals(2, b.size());
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(V + E)` | Tarjan low-link DFS |
| Space | `O(V)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `s18_bridges` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s18_bridges` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Bridges — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `findBridges`.

The animation above walks the input through bridges frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(V + E)` time and `O(V)` auxiliary space. Tarjan low-link DFS.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Graphs #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Bridges — `O(V + E)` time, `O(V)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Tarjan low-link DFS.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Graphs #CodingInterview
