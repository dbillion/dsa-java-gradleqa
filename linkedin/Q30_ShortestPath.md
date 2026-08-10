# Q30 — Find the shortest path between two nodes in an unweighted graph.

> Interview Question · Topic: **Graphs** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q30_ShortestPath](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q30_ShortestPath.gif)

## 2. How it works (diagram)

![Q30_shortestPath](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q30_shortestPath.png)

## 3. The function

```java
public static OptionalInt shortestPath(char[][] grid, int[] start, int[] end) {
        if (grid[start[0]][start[1]] == '#' || grid[end[0]][end[1]] == '#') return OptionalInt.empty();
        var q = new ArrayDeque<int[]>(); q.add(new int[]{start[0], start[1], 0});
        var seen = new HashSet<String>(); seen.add(start[0] + "," + start[1]);
        while (!q.isEmpty()) {
            var cur = q.poll();
            if (cur[0] == end[0] && cur[1] == end[1]) return OptionalInt.of(cur[2]);
            for (int[] d : new int[][]{{1,0},{-1,0},{0,1},{0,-1}}) {
                int nr = cur[0] + d[0], nc = cur[1] + d[1];
                String key = nr + "," + nc;
                if (nr >= 0 && nc >= 0 && nr < grid.length && nc < grid[0].length
                        && grid[nr][nc] != '#' && seen.add(key))
                    q.add(new int[]{nr, nc, cur[2] + 1});
            }
        }
        return OptionalInt.empty();
    }
```

## 4. The unit test (JUnit 5, passing)

```java
char[][] g = {{'.','.','.'},{'.','#','.'},{'.','.','.'}};
 assertEquals(4, Algorithms.shortestPath(g, new int[]{0,0}, new int[]{2,2}).getAsInt());
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(V + E)` | BFS layering is optimal on unweighted graphs |
| Space | `O(V)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q30_shortest_path` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q30_shortest_path` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Find the shortest path between two nodes in an unweighted graph. — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `shortestPath`.

The animation above walks the input through find the shortest path between two nodes in an unweighted graph. frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(V + E)` time and `O(V)` auxiliary space. BFS layering is optimal on unweighted graphs.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Graphs #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Find the shortest path between two nodes in an unweighted graph. — `O(V + E)` time, `O(V)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. BFS layering is optimal on unweighted graphs.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Graphs #CodingInterview
