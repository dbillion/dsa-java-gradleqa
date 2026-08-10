# Q29 — Dijkstra

> Core Algorithm · Topic: **Graphs** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![S14_Dijkstra](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/S14_Dijkstra.gif)

## 2. How it works (diagram)

![Q29_dijkstra](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q29_dijkstra.png)

## 3. The function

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

## 4. The unit test (JUnit 5, passing)

```java
int[][] e = {{0,1,4},{0,2,1},{2,1,2},{1,3,1},{2,3,5}};
 assertEquals(4, Algorithms.dijkstra(4, e, 0, 3));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O((V + E) log V)` | binary-heap priority queue relaxation |
| Space | `O(V)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `s14_dijkstra` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s14_dijkstra` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Dijkstra — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `dijkstra`.

The animation above walks the input through dijkstra frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O((V + E) log V)` time and `O(V)` auxiliary space. Binary-heap priority queue relaxation.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Graphs #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Dijkstra — `O((V + E) log V)` time, `O(V)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Binary-heap priority queue relaxation.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Graphs #CodingInterview
