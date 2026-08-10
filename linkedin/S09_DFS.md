# A6 — Implement depth-first search (as a lazy generator over a Graph).

> Core Algorithm · Topic: **Graphs** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![S09_DFS](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/S09_DFS.gif)

## 2. How it works (diagram)

![A6_dfs](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/A6_dfs.png)

## 3. The function

```java
public static <N> List<N> dfs(Map<N, List<N>> graph, N start) {
        var visited = new LinkedHashSet<N>();
        var stack = new ArrayDeque<N>(); stack.push(start);
        while (!stack.isEmpty()) {
            var cur = stack.pop();
            if (visited.add(cur))
                for (var nb : graph.getOrDefault(cur, List.of())) if (!visited.contains(nb)) stack.push(nb);
        }
        return new ArrayList<>(visited);
    }
```

## 4. The unit test (JUnit 5, passing)

```java
Map<String, List<String>> g = Map.of("A", List.of("B","C"), "B", List.of("D"), "C", List.of(), "D", List.of());
 assertEquals(List.of("A","C","B","D"), Algorithms.dfs(g, "A"));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(V + E)` | explicit stack / recursion depth |
| Space | `O(V)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `s09_dfs` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s09_dfs` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Implement depth-first search (as a lazy generator over a Graph). — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `dfs`.

The animation above walks the input through implement depth-first search (as a lazy generator over a graph). frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(V + E)` time and `O(V)` auxiliary space. Explicit stack / recursion depth.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Graphs #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Implement depth-first search (as a lazy generator over a Graph). — `O(V + E)` time, `O(V)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Explicit stack / recursion depth.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Graphs #CodingInterview
