# G0 — Astar

> Algorithm · Topic: **Graphs** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Astar](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Astar.gif)

## 2. How it works (diagram)

![G_astar](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/G_astar.png)

## 3. The function

```java
public static OptionalInt astar(char[][] grid, int[] start, int[] end) {
        int m = grid.length, n = grid[0].length;
        var open = new PriorityQueue<int[]>(Comparator.comparingInt(a -> a[2]));
        open.add(new int[]{start[0], start[1], manhattan(start[0], start[1], end)});
        var g = new HashMap<String, Integer>(); g.put(start[0] + "," + start[1], 0);
        var seen = new HashSet<String>();
        while (!open.isEmpty()) {
            var cur = open.poll();
            String key = cur[0] + "," + cur[1];
            if (seen.contains(key)) continue; seen.add(key);
            if (cur[0] == end[0] && cur[1] == end[1]) return OptionalInt.of(cur[2] - manhattan(cur[0], cur[1], end));
            for (int[] d : new int[][]{{1,0},{-1,0},{0,1},{0,-1}}) {
                int nr = cur[0] + d[0], nc = cur[1] + d[1];
                if (nr < 0 || nc < 0 || nr >= m || nc >= n || grid[nr][nc] == '#') continue;
                int ng = g.get(key) + 1;
                String nk = nr + "," + nc;
                if (ng < g.getOrDefault(nk, Integer.MAX_VALUE)) {
                    g.put(nk, ng); open.add(new int[]{nr, nc, ng + manhattan(nr, nc, end)});
                }
            }
        }
        return OptionalInt.empty();
    }
```

## 4. The unit test (JUnit 5, passing)

```java
char[][] g = {{'.','.','.'},{'.','#','.'},{'.','.','.'}};
 assertEquals(4, Algorithms.astar(g, new int[]{0,0}, new int[]{2,2}).getAsInt());
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(E log V)` | Dijkstra plus an admissible heuristic; optimal if consistent |
| Space | `O(V)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `astar` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `astar` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Astar — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `astar`.

The animation above walks the input through astar frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(E log V)` time and `O(V)` auxiliary space. Dijkstra plus an admissible heuristic; optimal if consistent.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Graphs #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Astar — `O(E log V)` time, `O(V)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Dijkstra plus an admissible heuristic; optimal if consistent.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Graphs #CodingInterview
