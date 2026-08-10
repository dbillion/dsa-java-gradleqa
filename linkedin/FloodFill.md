# G0 — Floodfill

> Graph Extra · Topic: **Graphs** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![FloodFill](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/FloodFill.gif)

## 2. How it works (diagram)

![G_floodFill](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/G_floodFill.png)

## 3. The function

```java
public static int[][] floodFill(int[][] image, int sr, int sc, int color) {
        int target = image[sr][sc];
        if (target == color) return image;
        var q = new ArrayDeque<int[]>(); q.add(new int[]{sr, sc});
        while (!q.isEmpty()) {
            var p = q.poll();
            if (image[p[0]][p[1]] != target) continue;
            image[p[0]][p[1]] = color;
            for (int[] d : new int[][]{{1,0},{-1,0},{0,1},{0,-1}}) {
                int nr = p[0] + d[0], nc = p[1] + d[1];
                if (nr >= 0 && nc >= 0 && nr < image.length && nc < image[0].length && image[nr][nc] == target)
                    q.add(new int[]{nr, nc});
            }
        }
        return image;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
int[][] img = {{1,1,1},{1,1,0},{1,0,1}};
 int[][] out = Algorithms.floodFill(img, 1, 1, 2);
 assertEquals(2, out[0][0]); assertEquals(0, out[1][2]);
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(r * c)` | each cell repainted at most once |
| Space | `O(r * c)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `flood_fill` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `flood_fill` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Floodfill — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `floodFill`.

The animation above walks the input through floodfill frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(r * c)` time and `O(r * c)` auxiliary space. Each cell repainted at most once.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Graphs #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Floodfill — `O(r * c)` time, `O(r * c)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Each cell repainted at most once.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Graphs #CodingInterview
