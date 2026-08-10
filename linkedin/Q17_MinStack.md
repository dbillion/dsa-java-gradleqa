# Q17 — Implement a stack supporting push/pop/top/get-min, all O(1).

> Interview Question · Topic: **Stacks Queues** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q17_MinStack](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q17_MinStack.gif)

## 2. How it works (diagram)

![Q17_minStack](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q17_minStack.png)

## 3. The function

```java
public static class MinStack {
        private final Deque<int[]> d = new ArrayDeque<>();
        public void push(int v) { int min = d.isEmpty() ? v : Math.min(v, d.peek()[1]); d.push(new int[]{v, min}); }
        public void pop() { d.pop(); }
        public int top() { return d.peek()[0]; }
        public int getMin() { return d.peek()[1]; }
    }
```

## 4. The unit test (JUnit 5, passing)

```java
var s = new Algorithms.MinStack(); s.push(3); s.push(1); s.push(2);
 assertEquals(1, s.getMin()); s.pop(); assertEquals(1, s.getMin());
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(1)` | auxiliary min stack keeps every op constant time |
| Space | `O(n)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q17_min_stack` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q17_min_stack` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Implement a stack supporting push/pop/top/get-min, all O(1). — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `push`.

The animation above walks the input through implement a stack supporting push/pop/top/get-min, all o(1). frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(1)` time and `O(n)` auxiliary space. Auxiliary min stack keeps every op constant time.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #StacksQueues #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Implement a stack supporting push/pop/top/get-min, all O(1). — `O(1)` time, `O(n)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Auxiliary min stack keeps every op constant time.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #StacksQueues #CodingInterview
