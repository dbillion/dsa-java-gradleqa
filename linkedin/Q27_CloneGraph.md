# Q27 — Clone graph

> Interview Question · Topic: **Graphs** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q27_CloneGraph](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q27_CloneGraph.gif)

## 2. How it works (diagram)

![Q27_cloneGraph](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q27_cloneGraph.png)

## 3. The function

```java
public static class GraphNode {
        int val; List<GraphNode> neighbors = new ArrayList<>();
        GraphNode(int v) { this.val = v; }
    }
```

## 4. The unit test (JUnit 5, passing)

```java
var n0 = new Algorithms.GraphNode(0);
 var n1 = new Algorithms.GraphNode(1);
 n0.neighbors.add(n1); n1.neighbors.add(n0);
 var clone = Algorithms.cloneGraph(n0);
 assertNotSame(n0, clone);
 assertEquals(1, clone.neighbors.size());
 assertEquals(0, clone.neighbors.get(0).neighbors.get(0).val); // points back to clone(0)
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(V + E)` | DFS with an original -> copy map |
| Space | `O(V)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q27_clone_graph` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q27_clone_graph` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Clone graph — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `GraphNode`.

The animation above walks the input through clone graph frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(V + E)` time and `O(V)` auxiliary space. DFS with an original -> copy map.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Graphs #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Clone graph — `O(V + E)` time, `O(V)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. DFS with an original -> copy map.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Graphs #CodingInterview
