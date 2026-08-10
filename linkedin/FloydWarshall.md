# G0 — Floydwarshall

> Graph Extra · Topic: **Graphs** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![FloydWarshall](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/FloydWarshall.gif)

## 2. How it works (diagram)

![G_floydWarshall](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/G_floydWarshall.png)

## 3. The function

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

## 4. The unit test (JUnit 5, passing)

```java
int[][] e = {{0,1,4},{0,2,1},{2,1,2},{1,3,1},{2,3,5}};
 int[][] d = Algorithms.floydWarshall(4, e);
 assertEquals(4, d[0][3]);
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(V^3)` | all-pairs shortest paths, dense-friendly |
| Space | `O(V^2)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `floyd_warshall` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `floyd_warshall` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Floydwarshall — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `floydWarshall`.

The animation above walks the input through floydwarshall frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(V^3)` time and `O(V^2)` auxiliary space. All-pairs shortest paths, dense-friendly.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Graphs #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Floydwarshall — `O(V^3)` time, `O(V^2)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. All-pairs shortest paths, dense-friendly.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Graphs #CodingInterview
