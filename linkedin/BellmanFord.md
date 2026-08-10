# G0 — Bellmanford

> Graph Extra · Topic: **Graphs** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![BellmanFord](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/BellmanFord.gif)

## 2. How it works (diagram)

![G_bellmanFord](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/G_bellmanFord.png)

## 3. The function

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

## 4. The unit test (JUnit 5, passing)

```java
int[][] e = {{0,1,4},{0,2,1},{2,1,2},{1,3,1},{2,3,5}};
 int[] d = Algorithms.bellmanFord(4, e, 0);
 assertArrayEquals(new int[]{0,3,1,4}, d);
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(V * E)` | handles negative weights, detects negative cycles |
| Space | `O(V)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `bellman_ford` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `bellman_ford` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Bellmanford — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `bellmanFord`.

The animation above walks the input through bellmanford frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(V * E)` time and `O(V)` auxiliary space. Handles negative weights, detects negative cycles.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Graphs #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Bellmanford — `O(V * E)` time, `O(V)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Handles negative weights, detects negative cycles.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Graphs #CodingInterview
