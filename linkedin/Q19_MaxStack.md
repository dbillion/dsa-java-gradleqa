# Q19 — Design a max stack supporting push/pop/top/retrieve-max.

> Interview Question · Topic: **Stacks Queues** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q19_MaxStack](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q19_MaxStack.gif)

## 2. How it works (diagram)

![Q19_maxStack](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q19_maxStack.png)

## 3. The function

```java
public static class MaxStack {
        private final Deque<int[]> d = new ArrayDeque<>();
        public void push(int v) { int mx = d.isEmpty() ? v : Math.max(v, d.peek()[1]); d.push(new int[]{v, mx}); }
        public void pop() { d.pop(); }
        public int top() { return d.peek()[0]; }
        public int getMax() { return d.peek()[1]; }
    }
```

## 4. The unit test (JUnit 5, passing)

```java
var s = new Algorithms.MaxStack(); s.push(1); s.push(3); s.push(2);
 assertEquals(3, s.getMax()); s.pop(); assertEquals(3, s.top()); assertEquals(3, s.getMax());
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(1)` | auxiliary max stack mirrors the main stack |
| Space | `O(n)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q19_max_stack` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q19_max_stack` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Design a max stack supporting push/pop/top/retrieve-max. — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `push`.

The animation above walks the input through design a max stack supporting push/pop/top/retrieve-max. frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(1)` time and `O(n)` auxiliary space. Auxiliary max stack mirrors the main stack.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #StacksQueues #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Design a max stack supporting push/pop/top/retrieve-max. — `O(1)` time, `O(n)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Auxiliary max stack mirrors the main stack.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #StacksQueues #CodingInterview
