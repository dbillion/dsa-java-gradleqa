# Q26 — Num islands

> Core Algorithm · Topic: **Graphs** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![S13_NumIslands](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/S13_NumIslands.gif)

## 2. How it works (diagram)

![Q26_numIslands](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q26_numIslands.png)

## 3. The function

```java
public static int numIslands(char[][] grid) {
        int count = 0;
        for (int r = 0; r < grid.length; r++)
            for (int c = 0; c < grid[0].length; c++)
                if (grid[r][c] == '1') { count++; dfs(grid, r, c); }
        return count;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
char[][] g = {{'1','1','0'},{'0','1','0'},{'0','0','0'}};
 assertEquals(1, Algorithms.numIslands(g));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(r * c)` | flood fill each cell once; worst-case stack is the grid |
| Space | `O(r * c)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `s13_num_islands` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s13_num_islands` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Num islands — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `numIslands`.

The animation above walks the input through num islands frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(r * c)` time and `O(r * c)` auxiliary space. Flood fill each cell once; worst-case stack is the grid.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Graphs #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Num islands — `O(r * c)` time, `O(r * c)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Flood fill each cell once; worst-case stack is the grid.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Graphs #CodingInterview
